"""Chỉ số đánh giá hồi quy. Chủ: TV1.

Mọi chỉ số trên dữ liệu chưa thấy đều tính trên thang km.
"""

import numpy as np


def mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Mean Absolute Error (km)."""
    raise NotImplementedError("TODO(TV1)")


def mse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Mean Squared Error (km²)."""
    raise NotImplementedError("TODO(TV1)")


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Root Mean Squared Error (km)."""
    raise NotImplementedError("TODO(TV1)")


def r2(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Hệ số xác định R² trên dữ liệu được truyền vào (train hoặc fold test)."""
    raise NotImplementedError("TODO(TV1)")


def regression_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    """Trả về {"r2", "mse", "rmse", "mae"} cho một cặp y_true, y_pred."""
    raise NotImplementedError("TODO(TV1)")


def log_to_km(y_pred_log: np.ndarray, train_resid_log: np.ndarray | None = None) -> np.ndarray:
    """Đổi dự đoán trên thang log về km.

    exp(log ŷ) cho trung vị chứ không phải trung bình. Nếu truyền phần dư log
    trên train thì nhân thêm hệ số smearing (Duan): mean(exp(resid)).
    TV2 quyết định có dùng smearing hay không và ghi lý do ở mục 3.1 hoặc M2.
    """
    raise NotImplementedError("TODO(TV1)")
