"""Kiểu dữ liệu vào/ra của API FastAPI."""

from typing import Annotated, Literal, Self

from pydantic import BaseModel, Field, FiniteFloat, StrictStr, model_validator

MODEL_NAME = "M3"
FeatureValue = Annotated[float, Field(strict=True, allow_inf_nan=False)] | StrictStr


class FeatureSpec(BaseModel):
    """Metadata dùng để dựng form và cảnh báo ngoại suy."""

    name: str = Field(min_length=1)
    label: str = Field(min_length=1)
    kind: Literal["numeric", "categorical"]
    unit: str | None = None
    min: FiniteFloat | None = None
    max: FiniteFloat | None = None
    default: FeatureValue
    levels: list[str] | None = None

    @model_validator(mode="after")
    def validate_domain(self) -> Self:
        if self.kind == "numeric":
            if (
                self.min is None or self.max is None
                or not isinstance(self.default, float)
                or not self.min <= self.default <= self.max
                or self.levels is not None
            ):
                raise ValueError("Biến số cần min, max và giá trị mặc định hợp lệ.")
        elif not self.levels or self.default not in self.levels or len(set(self.levels)) != len(self.levels):
            raise ValueError("Biến phân loại cần danh sách mức và giá trị mặc định hợp lệ.")
        return self


class ModelMetrics(BaseModel):
    r2: FiniteFloat | None = None
    rmse: FiniteFloat | None = Field(default=None, ge=0)
    mae: FiniteFloat | None = Field(default=None, ge=0)


class MetaResponse(BaseModel):
    model: Literal["M3"]
    formula: str
    features: list[FeatureSpec] = Field(min_length=1)
    cv: ModelMetrics | None = None

    @model_validator(mode="after")
    def unique_features(self) -> Self:
        if len({spec.name for spec in self.features}) != len(self.features):
            raise ValueError("Tên biến trong metadata phải duy nhất.")
        return self


class PredictRequest(BaseModel):
    features: dict[str, FeatureValue]


class Prediction(BaseModel):
    prediction_km: float
    pi_low_km: FiniteFloat
    pi_high_km: FiniteFloat


class PredictResponse(Prediction):
    warnings: list[str] = Field(default_factory=list)


class EffectRequest(PredictRequest):
    vary: str
    n_points: int = Field(default=30, ge=2, le=200)


class EffectPoint(Prediction):
    x: float | str


class DataPoint(BaseModel):
    x: float | str
    y: float
    label: str | None = None
