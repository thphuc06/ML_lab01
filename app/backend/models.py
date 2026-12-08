"""Nạp bản xuất M3 và tính khoảng dự báo cho một xe mới."""

import logging
from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd

from evrange import config, export
from schemas import MODEL_NAME, MetaResponse, Prediction

log = logging.getLogger("uvicorn.error")


@dataclass
class LoadedModel:
    estimator: Any
    metadata: MetaResponse

    def predict(self, rows: list[dict[str, float | str]]) -> list[Prediction]:
        frame = pd.DataFrame(rows, columns=[feature.name for feature in self.metadata.features])
        summary = self.estimator.get_prediction(frame).summary_frame(alpha=0.05)
        predictions = summary[["mean", "obs_ci_lower", "obs_ci_upper"]].to_numpy(dtype=float)
        if (
            predictions.shape != (len(frame), 3)
            or not np.isfinite(predictions).all()
            or not (predictions[:, 1] <= predictions[:, 2]).all()
        ):
            raise ValueError("Dự đoán hoặc khoảng dự báo không hợp lệ.")
        return [
            Prediction(prediction_km=mean, pi_low_km=lower, pi_high_km=upper)
            for mean, lower, upper in predictions
        ]


def load_m3() -> LoadedModel | None:
    try:
        estimator, metadata = export.load_model(MODEL_NAME)
        if metadata.get("target_scale") != "km":
            raise ValueError("M3 phải dự đoán trên thang km.")
        specs = MetaResponse.model_validate(metadata)
        if [feature.name for feature in specs.features] != config.APP_FEATURES:
            raise ValueError("Metadata M3 phải khớp danh sách thông số của ứng dụng.")
        if getattr(getattr(estimator, "model", None), "formula", None) != specs.formula:
            raise ValueError("Công thức M3 không khớp metadata.")

        model = LoadedModel(estimator, specs)
        model.predict([{feature.name: feature.default for feature in specs.features}])
    except FileNotFoundError:
        log.warning("Chưa có bản xuất M3. Chạy notebook M3 để tạo mô hình và metadata.")
        return None
    except Exception:
        log.exception("Không sử dụng được bản xuất M3.")
        return None

    log.info("Đã nạp mô hình %s", MODEL_NAME)
    return model
