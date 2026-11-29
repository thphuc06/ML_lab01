"""Backend của app: nạp mô hình đã train, trả dự đoán cho frontend React. Chủ: TV3.

Chạy (ở thư mục gốc repo, đã kích hoạt .venv):
    uvicorn main:app --reload --port 8000 --app-dir app/backend

Mô hình và meta được notebooks/M3_multiple_app.ipynb lưu bằng evrange.export.save_model
vào results/models/. Backend chỉ nạp lại, không train.

API:
    GET  /api/health     kiểm tra backend sống, mô hình đã nạp chưa
    GET  /api/meta       danh sách biến (min/max/mức), công thức, R², RMSE, MAE của CV
    POST /api/predict    range dự đoán + khoảng dự báo 95% + cảnh báo ngoại suy
    POST /api/effect     đường dự đoán khi thay đổi một biến, các biến khác giữ nguyên
    GET  /api/data       điểm dữ liệu thật (x, range_km) để vẽ scatter
"""

import logging
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import (
    DataPoint,
    EffectPoint,
    EffectRequest,
    MetaResponse,
    PredictRequest,
    PredictResponse,
)

log = logging.getLogger("uvicorn.error")

MODEL_NAME = "M3"  # TODO(TV3): đổi nếu nhóm chọn mô hình khác cho app (thống nhất với TV4)

state: dict[str, Any] = {"model": None, "meta": None}


@asynccontextmanager
async def lifespan(_: FastAPI):
    try:
        from evrange import export

        state["model"], state["meta"] = export.load_model(MODEL_NAME)
        log.info("Đã nạp mô hình %s", MODEL_NAME)
    except Exception as exc:  # chưa có mô hình hoặc export chưa viết xong
        log.warning("Chưa nạp được mô hình %s: %s", MODEL_NAME, exc)
    yield


app = FastAPI(title="EV Range Predictor", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def require_model() -> tuple[Any, dict]:
    if state["model"] is None:
        raise HTTPException(503, f"Chưa nạp được mô hình {MODEL_NAME}. Chạy notebook M3 để lưu mô hình.")
    return state["model"], state["meta"]


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "model": MODEL_NAME, "model_loaded": state["model"] is not None}


@app.get("/api/meta", response_model=MetaResponse)
def meta() -> MetaResponse:
    _, meta = require_model()
    # TODO(TV3): dựng MetaResponse từ meta đã lưu (features, formula, cv)
    raise HTTPException(501, "TODO(TV3): /api/meta")


@app.post("/api/predict", response_model=PredictResponse)
def predict(req: PredictRequest) -> PredictResponse:
    model, meta = require_model()
    # TODO(TV3):
    # 1. Dựng DataFrame một dòng từ req.features (đúng tên cột chuẩn trong evrange.config).
    # 2. model.get_prediction(df).summary_frame(alpha=0.05): mean, obs_ci_lower, obs_ci_upper
    #    (khoảng dự báo cho một xe mới, không phải khoảng tin cậy của trung bình).
    # 3. Nếu mô hình dùng log thì đổi về km.
    # 4. So với min/max, levels trong meta để thêm cảnh báo ngoại suy.
    raise HTTPException(501, "TODO(TV3): /api/predict")


@app.post("/api/effect", response_model=list[EffectPoint])
def effect(req: EffectRequest) -> list[EffectPoint]:
    model, meta = require_model()
    # TODO(TV3): cho req.vary chạy từ min đến max (hoặc qua các mức), giữ nguyên các biến khác,
    # trả về dự đoán và khoảng dự báo tại từng điểm.
    raise HTTPException(501, "TODO(TV3): /api/effect")


@app.get("/api/data", response_model=list[DataPoint])
def data_points(x: str) -> list[DataPoint]:
    # TODO(TV3): evrange.data.load_clean(), trả về (x, range_km, tên xe) cho biểu đồ scatter
    raise HTTPException(501, "TODO(TV3): /api/data")
