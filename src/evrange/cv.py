"""Đánh giá chéo GroupKFold theo mẫu xe. Chủ: TV1.

Cả nhóm dùng chung get_folds() nên 5 mô hình được đánh giá trên đúng cùng các fold.

Cách một notebook mô hình dùng:

    def fit(train_df):
        return smf.ols("range_km ~ battery_kwh", data=train_df).fit()

    def predict(model, test_df):
        return model.predict(test_df).to_numpy()   # phải trả về km

    result = cv.cross_validate(df, fit, predict)
    result.summary()        # {"r2": {"mean", "std", "folds"}, "rmse": ..., "mae": ...}
"""

from dataclasses import dataclass
from typing import Any, Callable

import numpy as np
import pandas as pd

from evrange import config

FitFn = Callable[[pd.DataFrame], Any]
PredictFn = Callable[[Any, pd.DataFrame], np.ndarray]


@dataclass
class CVResult:
    """Kết quả đánh giá chéo của một mô hình.

    Attributes:
        fold_metrics: mỗi dòng một fold, cột fold, r2, mse, rmse, mae (tính bằng km).
        oof: dự đoán out-of-fold, cột ID_COL, fold, y_true, y_pred (km).
    """

    fold_metrics: pd.DataFrame
    oof: pd.DataFrame

    def summary(self) -> dict:
        """Trả về {metric: {"mean", "std", "folds"}} cho r2, mse, rmse, mae.

        Đúng định dạng trường "cv" trong results/metrics/Mx.json (docs/quy_uoc.md).
        """
        raise NotImplementedError("TODO(TV1)")


def get_folds(df: pd.DataFrame) -> list[tuple[np.ndarray, np.ndarray]]:
    """Chia df thành config.N_SPLITS fold theo config.GROUP_COL.

    Dùng GroupKFold (hoặc StratifiedGroupKFold nếu cần cân bằng target),
    cố định thứ tự bằng config.SEED để mọi người ra cùng một cách chia.

    Returns:
        Danh sách (train_idx, test_idx), chỉ số vị trí dòng trong df.
    """
    raise NotImplementedError("TODO(TV1)")


def cross_validate(df: pd.DataFrame, fit: FitFn, predict: PredictFn) -> CVResult:
    """Chạy đánh giá chéo cho một mô hình bất kỳ.

    Với mỗi fold: model = fit(train_df), y_pred = predict(model, test_df),
    tính metric bằng evrange.metrics.regression_metrics trên thang km.

    Args:
        df: dữ liệu sạch (load_clean()).
        fit: hàm nhận train DataFrame, trả về mô hình đã fit.
        predict: hàm nhận (mô hình, test DataFrame), trả về dự đoán range_km (km).
            Mô hình dùng log thì tự đổi ngược về km trong hàm này.
    """
    raise NotImplementedError("TODO(TV1)")
