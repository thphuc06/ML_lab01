"""Kiểu dữ liệu vào/ra của API. Chủ: TV3.

Frontend (app/frontend/src/api.js) gọi đúng các kiểu này.
"""

from typing import Literal

from pydantic import BaseModel, Field


class FeatureSpec(BaseModel):
    """Mô tả một biến đầu vào để frontend tự dựng form và cảnh báo ngoại suy."""

    name: str                                   # tên cột chuẩn, ví dụ "battery_kwh"
    label: str                                  # nhãn hiển thị, ví dụ "Dung lượng pin"
    kind: Literal["numeric", "categorical"]
    unit: str | None = None                     # "kWh", "km/h", ...
    min: float | None = None                    # min trên dữ liệu train (biến số)
    max: float | None = None                    # max trên dữ liệu train (biến số)
    default: float | str | None = None          # giá trị mặc định trong form (ví dụ trung vị)
    levels: list[str] | None = None             # các mức (biến phân loại)


class ModelMetrics(BaseModel):
    r2: float
    rmse: float
    mae: float


class MetaResponse(BaseModel):
    model: str                                  # "M3" hoặc mô hình nhóm chọn
    formula: str
    features: list[FeatureSpec]
    cv: ModelMetrics                            # chỉ số đánh giá chéo (km)


class PredictRequest(BaseModel):
    features: dict[str, float | str] = Field(..., description="{tên biến: giá trị}")


class PredictResponse(BaseModel):
    prediction_km: float
    pi_low_km: float                            # khoảng dự báo 95%
    pi_high_km: float
    warnings: list[str] = []                    # cảnh báo ngoại suy


class EffectRequest(BaseModel):
    features: dict[str, float | str]            # giá trị hiện tại của mọi biến
    vary: str                                   # biến cần thay đổi
    n_points: int = 30


class EffectPoint(BaseModel):
    x: float | str
    prediction_km: float
    pi_low_km: float
    pi_high_km: float


class DataPoint(BaseModel):
    x: float | str
    y: float                                    # range_km thật
    label: str | None = None                    # tên xe (tooltip)
