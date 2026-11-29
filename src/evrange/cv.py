"""Đánh giá chéo GroupKFold theo mẫu xe. Chủ: TV1.

Cả nhóm dùng chung get_folds() nên mọi mô hình được đánh giá trên đúng cùng các fold.

Cách một notebook mô hình dùng:

    def fit(train_df):
        return smf.ols("range_km ~ battery_kwh", data=train_df).fit()

    def predict(model, test_df):
        return model.predict(test_df).to_numpy()   # phải trả về km

    result = cv.cross_validate(df, fit, predict)
    result.summary()        # {"r2": {"mean", "std", "folds"}, "rmse": ..., "mae": ..., "mse": ...}
"""

from dataclasses import dataclass
from typing import Any, Callable

import numpy as np
import pandas as pd

from evrange import config, metrics

FitFn = Callable[[pd.DataFrame], Any]
PredictFn = Callable[[Any, pd.DataFrame], np.ndarray]

METRIC_NAMES = ["r2", "mse", "rmse", "mae"]


@dataclass
class CVResult:
    """Kết quả đánh giá chéo của một mô hình.

    Attributes:
        fold_metrics: mỗi dòng một fold, cột fold, n_test, r2, mse, rmse, mae (tính bằng km).
        oof: dự đoán out-of-fold, cột ID_COL, fold, y_true, y_pred (km).
    """

    fold_metrics: pd.DataFrame
    oof: pd.DataFrame

    def summary(self) -> dict:
        """{metric: {"mean", "std", "folds"}} cho r2, mse, rmse, mae. std là độ lệch chuẩn mẫu (ddof=1)."""
        return {
            m: {
                "mean": float(self.fold_metrics[m].mean()),
                "std": float(self.fold_metrics[m].std(ddof=1)),
                "folds": [float(v) for v in self.fold_metrics[m]],
            }
            for m in METRIC_NAMES
        }

    def summary_frame(self) -> pd.DataFrame:
        """Bảng mean ± std để hiển thị nhanh trong notebook."""
        s = self.summary()
        return pd.DataFrame({m: [s[m]["mean"], s[m]["std"]] for m in METRIC_NAMES}, index=["mean", "std"])


def fold_ids(df: pd.DataFrame) -> np.ndarray:
    """Số thứ tự fold (0..N_SPLITS-1) của từng dòng trong df.

    Các mẫu xe được xáo bằng config.SEED, sau đó xếp từ mẫu nhiều phiên bản nhất xuống,
    mỗi mẫu đưa vào fold đang ít dòng nhất. Như vậy:
      - mọi phiên bản của một mẫu xe nằm cùng một fold (không rò rỉ giữa train và test),
      - các fold có số dòng gần bằng nhau,
      - cách chia cố định với cùng seed, ai chạy cũng ra như nhau.
    """
    groups = df[config.GROUP_COL].to_numpy()
    uniq, counts = np.unique(groups, return_counts=True)
    rng = np.random.default_rng(config.SEED)
    order = rng.permutation(len(uniq))
    order = order[np.argsort(-counts[order], kind="stable")]

    sizes = np.zeros(config.N_SPLITS, dtype=int)
    fold_of_group: dict[str, int] = {}
    for gi in order:
        k = int(np.argmin(sizes))
        fold_of_group[uniq[gi]] = k
        sizes[k] += counts[gi]
    return np.array([fold_of_group[g] for g in groups])


def get_folds(df: pd.DataFrame) -> list[tuple[np.ndarray, np.ndarray]]:
    """Danh sách (train_idx, test_idx) theo vị trí dòng trong df, N_SPLITS fold theo mẫu xe."""
    ids = fold_ids(df)
    return [(np.flatnonzero(ids != k), np.flatnonzero(ids == k)) for k in range(config.N_SPLITS)]


def cross_validate(df: pd.DataFrame, fit: FitFn, predict: PredictFn) -> CVResult:
    """Chạy đánh giá chéo cho một mô hình bất kỳ.

    Với mỗi fold: model = fit(train_df), y_pred = predict(model, test_df), tính metric trên thang km.

    Args:
        df: dữ liệu sạch (load_clean()).
        fit: hàm nhận train DataFrame, trả về mô hình đã fit.
        predict: hàm nhận (mô hình, test DataFrame), trả về dự đoán range_km (km).
            Mô hình dùng log thì tự đổi ngược về km trong hàm này.
    """
    rows, oof_parts = [], []
    for k, (tr, te) in enumerate(get_folds(df)):
        train_df, test_df = df.iloc[tr], df.iloc[te]
        model = fit(train_df)
        y_pred = np.asarray(predict(model, test_df), dtype=float)
        y_true = test_df[config.TARGET].to_numpy(dtype=float)
        rows.append({"fold": k, "n_test": len(te), **metrics.regression_metrics(y_true, y_pred)})
        oof_parts.append(pd.DataFrame({
            config.ID_COL: test_df[config.ID_COL].to_numpy(),
            "fold": k,
            "y_true": y_true,
            "y_pred": y_pred,
        }))
    oof = pd.concat(oof_parts).sort_values(config.ID_COL).reset_index(drop=True)
    return CVResult(fold_metrics=pd.DataFrame(rows), oof=oof)
