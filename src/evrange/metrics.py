"""Chỉ số đánh giá hồi quy. Chủ: TV1.

Mọi chỉ số trên dữ liệu chưa thấy đều tính trên thang km.
"""

import numpy as np


def _arrays(y_true, y_pred) -> tuple[np.ndarray, np.ndarray]:
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    if y_true.shape != y_pred.shape:
        raise ValueError(f"Kích thước khác nhau: {y_true.shape} và {y_pred.shape}")
    return y_true, y_pred


def mae(y_true, y_pred) -> float:
    """Mean Absolute Error (km)."""
    y_true, y_pred = _arrays(y_true, y_pred)
    return float(np.mean(np.abs(y_true - y_pred)))


def mse(y_true, y_pred) -> float:
    """Mean Squared Error (km²)."""
    y_true, y_pred = _arrays(y_true, y_pred)
    return float(np.mean((y_true - y_pred) ** 2))


def rmse(y_true, y_pred) -> float:
    """Root Mean Squared Error (km)."""
    return float(np.sqrt(mse(y_true, y_pred)))


def r2(y_true, y_pred) -> float:
    """Hệ số xác định R² = 1 - SSE/SST trên dữ liệu được truyền vào (train hoặc fold test).

    Trên dữ liệu test, R² có thể âm nếu mô hình kém hơn việc đoán bằng trung bình của chính tập đó.
    """
    y_true, y_pred = _arrays(y_true, y_pred)
    sse = np.sum((y_true - y_pred) ** 2)
    sst = np.sum((y_true - y_true.mean()) ** 2)
    return float(1.0 - sse / sst)


def regression_metrics(y_true, y_pred) -> dict[str, float]:
    """Trả về {"r2", "mse", "rmse", "mae"} cho một cặp y_true, y_pred."""
    return {"r2": r2(y_true, y_pred), "mse": mse(y_true, y_pred), "rmse": rmse(y_true, y_pred), "mae": mae(y_true, y_pred)}


def log_to_km(y_pred_log, train_resid_log=None) -> np.ndarray:
    """Đổi dự đoán trên thang log về km.

    exp(log ŷ) cho trung vị chứ không phải trung bình. Nếu truyền phần dư log trên train thì
    nhân thêm hệ số smearing (Duan): mean(exp(resid)). TV2 quyết định có dùng smearing hay không.
    """
    pred = np.exp(np.asarray(y_pred_log, dtype=float))
    if train_resid_log is not None:
        pred = pred * float(np.mean(np.exp(np.asarray(train_resid_log, dtype=float))))
    return pred
