"""API dự đoán quãng đường bằng M3."""

import logging
from contextlib import asynccontextmanager
from typing import Any

import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from evrange import config, data
from models import LoadedModel, load_m3
from schemas import (
    MODEL_NAME,
    DataPoint,
    EffectPoint,
    EffectRequest,
    FeatureSpec,
    MetaResponse,
    Prediction,
    PredictRequest,
    PredictResponse,
)

log = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(application: FastAPI):
    application.state.model = load_m3()
    yield


app = FastAPI(title="EV Range Lab", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def require_model() -> LoadedModel:
    if app.state.model is None:
        raise HTTPException(503, "Chưa nạp được mô hình M3.")
    return app.state.model


def feature_error(name: str, message: str) -> dict:
    return {"loc": ["body", "features", name], "msg": message, "type": "value_error"}


def validate_features(specs: list[FeatureSpec], values: dict[str, float | str]) -> list[str]:
    errors = []
    warnings = []
    known = {spec.name for spec in specs}
    for name in sorted(values.keys() - known):
        errors.append(feature_error(name, "Tên thông số không hợp lệ."))

    for spec in specs:
        value = values.get(spec.name)
        if value is None:
            errors.append(feature_error(spec.name, f"Thiếu {spec.label.lower()}."))
        elif spec.kind == "categorical":
            if value not in spec.levels:
                errors.append(feature_error(spec.name, f"Chọn một giá trị hợp lệ cho {spec.label.lower()}."))
        elif not isinstance(value, float):
            errors.append(feature_error(spec.name, f"Nhập một số cho {spec.label.lower()}."))
        elif not spec.min <= value <= spec.max:
            unit = f" {spec.unit}" if spec.unit else ""
            low, high = (f"{bound:g}".replace(".", ",") for bound in (spec.min, spec.max))
            warnings.append(f"{spec.label} nằm ngoài miền huấn luyện ({low}–{high}{unit}).")

    if errors:
        raise HTTPException(422, errors)
    return warnings


def prediction_rows(model: LoadedModel, rows: list[dict[str, Any]]) -> list[Prediction]:
    try:
        return model.predict(rows)
    except (ValueError, ArithmeticError) as exc:
        raise HTTPException(422, "Không tính được dự đoán với các thông số này.") from exc
    except Exception as exc:
        log.exception("Lỗi dự đoán của %s", model.metadata.model)
        raise HTTPException(500, "Mô hình chưa trả được dự đoán.") from exc


def find_feature(metadata: MetaResponse, name: str) -> FeatureSpec:
    for spec in metadata.features:
        if spec.name == name:
            return spec
    raise HTTPException(422, "Biến được chọn không hợp lệ.")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "model": MODEL_NAME, "model_loaded": app.state.model is not None}


@app.get("/api/meta", response_model=MetaResponse)
def meta() -> MetaResponse:
    return require_model().metadata


@app.post("/api/predict", response_model=PredictResponse)
def predict(req: PredictRequest) -> PredictResponse:
    loaded = require_model()
    warnings = validate_features(loaded.metadata.features, req.features)
    return PredictResponse(**prediction_rows(loaded, [req.features])[0].model_dump(), warnings=warnings)


@app.post("/api/effect", response_model=list[EffectPoint])
def effect(req: EffectRequest) -> list[EffectPoint]:
    loaded = require_model()
    spec = find_feature(loaded.metadata, req.vary)
    validate_features(loaded.metadata.features, req.features)
    if spec.kind == "categorical":
        values = spec.levels
    elif spec.name == config.SEATS and spec.min.is_integer() and spec.max.is_integer():
        values = list(range(int(spec.min), int(spec.max) + 1))
    else:
        values = np.linspace(spec.min, spec.max, req.n_points).tolist()
    rows = [{**req.features, req.vary: value} for value in values]
    return [
        EffectPoint(x=value, **prediction.model_dump())
        for value, prediction in zip(values, prediction_rows(loaded, rows), strict=True)
    ]


@app.get("/api/data", response_model=list[DataPoint])
def data_points(x: str) -> list[DataPoint]:
    find_feature(require_model().metadata, x)
    try:
        observed = data.load_clean()
    except (OSError, ValueError):
        log.exception("Không đọc được dữ liệu quan sát")
        raise HTTPException(503, "Chưa đọc được dữ liệu quan sát.") from None

    if x not in observed.columns:
        raise HTTPException(422, "Bộ dữ liệu quan sát không có biến này.")

    return [
        DataPoint(x=value, y=distance, label=label)
        for value, distance, label in observed[[x, config.TARGET, config.NAME_COL]]
        .dropna()
        .itertuples(index=False, name=None)
    ]
