"""Chẩn đoán mô hình hồi quy tuyến tính dùng chung. Chủ: TV2.

Các hàm vẽ và kiểm định nhận mảng (fitted, resid) thay vì đối tượng statsmodels,
để dùng được cả cho Ridge/Lasso của scikit-learn (M5).

Cách một notebook mô hình dùng:

    res = smf.ols(formula, data=df).fit()
    coef = diagnostics.coef_table(res)
    stats = diagnostics.fit_stats(res)
    fig = diagnostics.plot_residuals_vs_fitted(res.fittedvalues, res.resid)
    fig = diagnostics.plot_qq(res.resid)
    diag = diagnostics.diagnose(res)
"""

import numpy as np
import pandas as pd
from matplotlib.figure import Figure


def coef_table(res) -> pd.DataFrame:
    """Bảng hệ số từ kết quả statsmodels OLS.

    Returns:
        DataFrame index là tên biến, cột: coef, std_err, t, p_value, ci_low, ci_high
        (khoảng tin cậy 95%).
    """
    raise NotImplementedError("TODO(TV2)")


def fit_stats(res) -> dict[str, float]:
    """Độ khớp trên train: {"r2", "adj_r2", "aic", "bic", "n_obs", "n_params"}."""
    raise NotImplementedError("TODO(TV2)")


def plot_residuals_vs_fitted(fitted: np.ndarray, resid: np.ndarray, title: str = "") -> Figure:
    """Hình phần dư theo giá trị dự đoán, có đường y = 0 (và đường làm mượt nếu muốn)."""
    raise NotImplementedError("TODO(TV2)")


def plot_qq(resid: np.ndarray, standardize: bool = True, title: str = "") -> Figure:
    """Q-Q plot của phần dư so với N(0, 1).

    standardize=True thì chia phần dư cho độ lệch chuẩn trước khi vẽ (lời dặn
    của thầy: sai số chuẩn hóa xấp xỉ N(0,1)).
    """
    raise NotImplementedError("TODO(TV2)")


def vif_table(X: pd.DataFrame) -> pd.DataFrame:
    """VIF của từng biến trong ma trận thiết kế X (đã có biến giả, chưa có hằng số).

    Returns:
        DataFrame cột: feature, vif; sắp giảm dần.
    """
    raise NotImplementedError("TODO(TV2)")


def jarque_bera(resid: np.ndarray) -> dict[str, float]:
    """Kiểm định Jarque–Bera về tính chuẩn của phần dư: {"stat", "p_value", "skew", "kurtosis"}."""
    raise NotImplementedError("TODO(TV2)")


def breusch_pagan(resid: np.ndarray, exog: np.ndarray | pd.DataFrame) -> dict[str, float]:
    """Kiểm định Breusch–Pagan về phương sai thay đổi: {"stat", "p_value"}.

    exog là ma trận thiết kế có hằng số (ví dụ res.model.exog).
    """
    raise NotImplementedError("TODO(TV2)")


def diagnose(res) -> dict[str, float]:
    """Gom các kiểm định cho một mô hình statsmodels.

    Returns:
        {"jarque_bera_p", "breusch_pagan_p", "max_vif"}, đúng trường "diagnostics"
        trong results/metrics/Mx.json.
    """
    raise NotImplementedError("TODO(TV2)")
