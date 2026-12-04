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

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from scipy import stats
from statsmodels.nonparametric.smoothers_lowess import lowess
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import jarque_bera as _sm_jarque_bera

# 1 - R² nhỏ hơn ngưỡng này thì coi như đa cộng tuyến hoàn hảo (VIF = inf)
_PERFECT_FIT_TOL = 1e-10


def coef_table(res) -> pd.DataFrame:
    """Bảng hệ số từ kết quả statsmodels OLS.

    Returns:
        DataFrame index là tên biến, cột: coef, std_err, t, p_value, ci_low, ci_high
        (khoảng tin cậy 95%).
    """
    ci = res.conf_int(alpha=0.05)
    return pd.DataFrame(
        {
            "coef": res.params,
            "std_err": res.bse,
            "t": res.tvalues,
            "p_value": res.pvalues,
            "ci_low": ci.iloc[:, 0],
            "ci_high": ci.iloc[:, 1],
        }
    )


def fit_stats(res) -> dict[str, float]:
    """Độ khớp trên train: {"r2", "adj_r2", "aic", "bic", "n_obs", "n_params"}."""
    return {
        "r2": float(res.rsquared),
        "adj_r2": float(res.rsquared_adj),
        "aic": float(res.aic),
        "bic": float(res.bic),
        "n_obs": int(res.nobs),
        # số tham số ước lượng, tính cả hệ số chặn (= số cột của ma trận thiết kế)
        "n_params": int(len(res.params)),
    }


def plot_residuals_vs_fitted(fitted: np.ndarray, resid: np.ndarray, title: str = "") -> Figure:
    """Hình phần dư theo giá trị dự đoán, có đường y = 0 (và đường làm mượt nếu muốn)."""
    fitted = np.asarray(fitted, dtype=float)
    resid = np.asarray(resid, dtype=float)

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.scatter(fitted, resid, s=14, alpha=0.6, color="#2a7f9e", edgecolor="none")
    ax.axhline(0, color="k", ls="--", lw=1)
    # Đường LOWESS: nếu phần dư "ngẫu nhiên quanh 0" thì đường này gần như nằm ngang trên y = 0.
    # Đường cong rõ là dấu hiệu dạng hàm chưa đúng (thiếu biến/biến đổi).
    smooth = lowess(resid, fitted, frac=0.6, return_sorted=True)
    ax.plot(smooth[:, 0], smooth[:, 1], color="#d1495b", lw=1.8, label="đường làm mượt (LOWESS)")
    ax.set(xlabel="Giá trị dự đoán", ylabel="Phần dư", title=title)
    ax.legend(fontsize=8, loc="best")
    fig.tight_layout()
    return fig


def plot_qq(resid: np.ndarray, standardize: bool = True, title: str = "") -> Figure:
    """Q-Q plot của phần dư so với N(0, 1).

    standardize=True thì chia phần dư cho độ lệch chuẩn trước khi vẽ (lời dặn
    của thầy: sai số chuẩn hóa xấp xỉ N(0,1)).
    """
    r = np.asarray(resid, dtype=float)
    if standardize:
        r = (r - r.mean()) / r.std(ddof=1)

    # probplot trả về (lượng phân vị lý thuyết của N(0,1), phần dư đã sắp tăng dần)
    (theo, sample), _ = stats.probplot(r, dist="norm")

    fig, ax = plt.subplots(figsize=(4.8, 4.5))
    ax.scatter(theo, sample, s=14, alpha=0.6, color="#2a7f9e", edgecolor="none")
    if standardize:
        # Nếu phần dư chuẩn hóa đúng là N(0,1) thì các điểm nằm trên đường y = x
        lim = [theo.min(), theo.max()]
        ax.plot(lim, lim, color="#d1495b", lw=1.5, label="y = x (N(0,1))")
        ylabel = "Phần dư chuẩn hóa"
    else:
        # Chưa chuẩn hóa: so với đường thẳng đi qua hai tứ phân vị (giống qqline của R)
        q1, q3 = np.percentile(sample, [25, 75])
        t1, t3 = stats.norm.ppf([0.25, 0.75])
        slope = (q3 - q1) / (t3 - t1)
        ax.plot(theo, q1 + slope * (theo - t1), color="#d1495b", lw=1.5, label="đường qua Q1, Q3")
        ylabel = "Phần dư"
    ax.set(xlabel="Phân vị lý thuyết N(0, 1)", ylabel=ylabel, title=title)
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    return fig


def vif_table(X: pd.DataFrame) -> pd.DataFrame:
    """VIF của từng biến trong ma trận thiết kế X (đã có biến giả, chưa có hằng số).

    VIF_j = 1 / (1 - R²_j), với R²_j là R² khi hồi quy cột j theo hằng số và mọi cột còn lại.
    Hằng số được thêm vào hồi quy phụ nhưng không được báo như một biến.
    Một biến duy nhất: VIF = 1. Đa cộng tuyến hoàn hảo: VIF = inf. Cột hằng: VIF = NaN.

    Returns:
        DataFrame cột: feature, vif; sắp giảm dần.
    """
    X = pd.DataFrame(X).astype(float)
    if X.isna().any().any():
        raise ValueError("vif_table: X còn giá trị thiếu; hãy bỏ hoặc điền trước khi tính VIF.")
    n, k = X.shape
    values = X.to_numpy()
    ones = np.ones((n, 1))

    vifs = []
    for j in range(k):
        y = values[:, j]
        sst = np.sum((y - y.mean()) ** 2)
        if sst == 0:  # cột hằng: không có biến thiên để giải thích
            vifs.append(np.nan)
            continue
        others = np.hstack([ones, np.delete(values, j, axis=1)])
        beta, *_ = np.linalg.lstsq(others, y, rcond=None)
        ssr = np.sum((y - others @ beta) ** 2)
        one_minus_r2 = ssr / sst
        vifs.append(np.inf if one_minus_r2 < _PERFECT_FIT_TOL else 1.0 / one_minus_r2)

    out = pd.DataFrame({"feature": X.columns, "vif": vifs})
    return out.sort_values("vif", ascending=False, na_position="last").reset_index(drop=True)


def jarque_bera(resid: np.ndarray) -> dict[str, float]:
    """Kiểm định Jarque–Bera về tính chuẩn của phần dư: {"stat", "p_value", "skew", "kurtosis"}.

    kurtosis là kurtosis thường (phân phối chuẩn = 3), không phải kurtosis dư.
    """
    stat, p, skew, kurt = _sm_jarque_bera(np.asarray(resid, dtype=float))
    return {"stat": float(stat), "p_value": float(p), "skew": float(skew), "kurtosis": float(kurt)}


def breusch_pagan(resid: np.ndarray, exog: np.ndarray | pd.DataFrame) -> dict[str, float]:
    """Kiểm định Breusch–Pagan về phương sai thay đổi: {"stat", "p_value"}.

    exog là ma trận thiết kế có hằng số (ví dụ res.model.exog).
    Dùng thống kê LM (n·R² của hồi quy phụ resid² theo exog), cùng cách với
    statsmodels.stats.diagnostic.het_breuschpagan mặc định.
    """
    lm, lm_p, _f, _f_p = het_breuschpagan(np.asarray(resid, dtype=float), np.asarray(exog, dtype=float))
    return {"stat": float(lm), "p_value": float(lm_p)}


def _design_without_const(res) -> pd.DataFrame:
    """Ma trận thiết kế của mô hình statsmodels, bỏ cột hằng số (cột không có biến thiên)."""
    X = pd.DataFrame(res.model.exog, columns=res.model.exog_names)
    is_const = X.nunique() <= 1
    return X.loc[:, ~is_const]


def diagnose(res) -> dict[str, float]:
    """Gom các kiểm định cho một mô hình statsmodels.

    Returns:
        {"jarque_bera_p", "breusch_pagan_p", "max_vif"}, đúng trường "diagnostics"
        trong results/metrics/Mx.json.
    """
    X = _design_without_const(res)
    max_vif = float(vif_table(X)["vif"].max()) if X.shape[1] > 0 else float("nan")
    return {
        "jarque_bera_p": jarque_bera(res.resid)["p_value"],
        "breusch_pagan_p": breusch_pagan(res.resid, res.model.exog)["p_value"],
        "max_vif": max_vif,
    }
