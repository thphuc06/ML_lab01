"""Sinh lại các bảng gọn (compact_*) và hình diag_grid của report từ dữ liệu sạch.

Trước đây các file này được biên tập tay, không có code tái lập. Script fit lại M1–M5 trên toàn bộ 477 xe
(đúng công thức trong results/metrics/Mx.json; M5 chọn alpha giống notebook M5), tính chẩn đoán bằng
evrange.diagnostics và ghi:

    report/tables/compact_eda_vif.tex      bảng 2.2  (thống kê mô tả + VIF bảy biến số)
    report/tables/compact_comparison.tex   bảng 4.1  (độ khớp train + đánh giá chéo, M1–M5)
    report/tables/compact_diag.tex         bảng 4.2  (DW, BP, JB, kurtosis, VIF)
    report/tables/compact_M1_M2.tex        bảng 4.3  (hệ số và kiểm định M1, M2 theo OLS, HC3, cụm)
    report/tables/compact_M3_coef.tex      bảng 4.4  (hệ số M3 theo OLS và cụm)
    report/figures/comparison/diag_grid.pdf/png  hình 4.2

Chạy ở thư mục gốc repo (khoảng 1 phút, phần lâu nhất là đánh giá chéo lồng nhau của Lasso):
    python scripts/make_compact_tables.py
"""

from __future__ import annotations

import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Lasso, Ridge
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from statsmodels.nonparametric.smoothers_lowess import lowess
from statsmodels.stats.stattools import durbin_watson

from evrange import config, cv, data, diagnostics, export

sys.stdout.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------------------------------------------------
# Định dạng số theo report: dấu phẩy thập phân, số âm và lũy thừa đặt trong môi trường toán.
# ---------------------------------------------------------------------------------------------------------


def num(x: float, d: int) -> str:
    s = f"{x:.{d}f}".replace(".", "{,}" if x < 0 else ",")
    return f"${s}$" if x < 0 else s


def sci(p: float) -> str:
    mant, exp = f"{p:.1e}".split("e")
    return f"${mant.replace('.', '{,}')}\\times10^{{{int(exp)}}}$"


def p2(p: float) -> str:
    """p < 0,001 viết dạng lũy thừa; còn lại 2 chữ số có nghĩa (0,004; 0,016; 0,38)."""
    return sci(p) if p < 1e-3 else f"{p:.2g}".replace(".", ",")


def p3(p: float) -> str:
    """Như p2, nhưng p >= 0,01 giữ 3 chữ số thập phân (dùng ở bảng hệ số M3)."""
    if p < 1e-3:
        return sci(p)
    return f"{p:.2g}".replace(".", ",") if p < 0.01 else f"{p:.3f}".replace(".", ",")


def pm(m: float, s: float, d: int) -> str:
    return f"${m:.{d}f} \\pm {s:.{d}f}$".replace(".", "{,}")


def tabular(header: str, rows: list[str], cols: str) -> str:
    body = "\n".join(rows)
    return f"\\begin{{tabular}}{{{cols}}}\n\\toprule\n{header} \\\\\n\\midrule\n{body}\n\\bottomrule\n\\end{{tabular}}\n"


def write_table(name: str, tex: str) -> None:
    path = config.TABLES_DIR / f"{name}.tex"
    path.write_text(tex, encoding="utf-8", newline="\n")
    print(f"  ghi {path.relative_to(config.ROOT)}")


# ---------------------------------------------------------------------------------------------------------
# Dữ liệu và mô hình
# ---------------------------------------------------------------------------------------------------------

df = data.load_clean()
groups = df[config.GROUP_COL]
metrics = {m: json.loads((config.METRICS_DIR / f"{m}.json").read_text(encoding="utf-8")) for m in
           ["M1", "M2", "M3", "M4", "M5"]}


def ols(m: str):
    return smf.ols(metrics[m]["formula"], data=df).fit()


def refit(res, cov_type: str):
    kw = {"cov_kwds": {"groups": groups}} if cov_type == "cluster" else {}
    return smf.ols(res.model.formula, data=df).fit(cov_type=cov_type, use_t=True, **kw)


res = {m: ols(m) for m in ["M1", "M2", "M3", "M4"]}

# M5: cùng pipeline và lưới alpha với notebook M5 (GroupKFold 4 fold theo mẫu xe để chọn alpha).
RIDGE_ALPHAS = np.logspace(-2, 4, 31)
LASSO_ALPHAS = np.logspace(-3, 2, 31)
FEATURES = config.NUMERIC_FEATURES + config.CATEGORICAL_FEATURES


def make_pipeline(estimator):
    pre = ColumnTransformer([
        ("num", StandardScaler(), config.NUMERIC_FEATURES),
        ("cat", OneHotEncoder(handle_unknown="ignore"), config.CATEGORICAL_FEATURES),
    ])
    return Pipeline([("preprocess", pre), ("regressor", estimator)])


def fit_grouped(train_df, estimator, alphas):
    splits = list(GroupKFold(n_splits=4).split(train_df, groups=train_df[config.GROUP_COL]))
    search = GridSearchCV(make_pipeline(estimator), {"regressor__alpha": alphas}, cv=splits,
                          scoring="neg_root_mean_squared_error", error_score="raise")
    return search.fit(train_df[FEATURES], train_df[config.TARGET]).best_estimator_


m5 = {"Ridge": fit_grouped(df, Ridge(), RIDGE_ALPHAS), "Lasso": fit_grouped(df, Lasso(max_iter=50_000), LASSO_ALPHAS)}
m5_cv = {
    name: cv.cross_validate(df, lambda tr, e=est, a=al: fit_grouped(tr, e, a),
                            lambda model, te: model.predict(te[FEATURES])).summary()
    for name, (est, al) in {"Ridge": (Ridge(), RIDGE_ALPHAS), "Lasso": (Lasso(max_iter=50_000), LASSO_ALPHAS)}.items()
}
y = df[config.TARGET].to_numpy()

# Phần dư và giá trị dự đoán trên tập fit đầy đủ (thứ tự dòng như dữ liệu sạch, sắp theo mẫu xe).
fitted = {m: r.fittedvalues.to_numpy() for m, r in res.items()}
resid = {m: r.resid.to_numpy() for m, r in res.items()}
fitted["M5"] = m5["Ridge"].predict(df[FEATURES])
resid["M5"] = y - fitted["M5"]


def rmse_train(m: str) -> float:
    return float(np.sqrt(np.mean(resid[m] ** 2)))


print("Fit xong M1–M5. alpha:", {k: v.named_steps["regressor"].alpha for k, v in m5.items()})

# ---------------------------------------------------------------------------------------------------------
# Bảng 2.2: thống kê mô tả và VIF bảy biến số
# ---------------------------------------------------------------------------------------------------------

TEN = {
    config.BATTERY: "Dung lượng pin (kWh)", config.EFFICIENCY: "Mức tiêu thụ điện (Wh/km)",
    config.TOP_SPEED: "Tốc độ tối đa (km/h)", config.ACCEL: "Tăng tốc 0--100 km/h (s)",
    config.FAST_CHARGE: "Công suất sạc nhanh DC (kW)", config.SEATS: "Số chỗ", config.LENGTH: "Chiều dài (mm)",
}
vif = diagnostics.vif_table(df[config.NUMERIC_FEATURES]).set_index("feature")["vif"]
rows = []
for col in config.NUMERIC_FEATURES:
    s = df[col]
    vals = [s.mean(), s.std(), s.min(), s.median(), s.max()]
    rows.append(f"{TEN[col]} & " + " & ".join(num(v, 1) for v in vals) + f" & {num(vif[col], 2)} \\\\")
write_table("compact_eda_vif", tabular("Biến số chính (đưa vào mô hình) & TB & ĐLC & Min & Trung vị & Max & VIF",
                                       rows, "lrrrrrr"))

# ---------------------------------------------------------------------------------------------------------
# Bảng 4.1: so sánh năm mô hình
# ---------------------------------------------------------------------------------------------------------


def cv_cells(s) -> str:
    return f"{pm(s['r2']['mean'], s['r2']['std'], 3)} & {pm(s['rmse']['mean'], s['rmse']['std'], 1)} & " \
           f"{pm(s['mae']['mean'], s['mae']['std'], 1)}"


rows = []
for m, ten, thang in [("M1", "M1 (Đơn)", "km"), ("M2", "M2 (Log-log)", "log"), ("M3", "M3 (Đa biến)", "km"),
                      ("M4", "M4 (Tương tác)", "km")]:
    r = res[m]
    rt = "-" if m == "M2" else num(rmse_train(m), 1)
    rows.append(f"{ten} & {thang} & {int(r.df_model) + 1} & {num(r.rsquared, 3)} & {num(r.rsquared_adj, 3)} & "
                f"{num(r.aic, 1)} & {num(r.bic, 1)} & {rt} & {cv_cells(metrics[m]['cv'])} \\\\")
n_cot = len(m5["Ridge"].named_steps["regressor"].coef_)
for name, ten in [("Ridge", "M5 (Ridge)*"), ("Lasso", "M5 (Lasso)")]:
    model = m5[name]
    pred = model.predict(df[FEATURES])
    r2 = 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)
    rt = np.sqrt(np.mean((y - pred) ** 2))
    tham_so = f"{n_cot + 1}"
    if name == "Lasso":
        tham_so += f" ({int(np.sum(model.named_steps['regressor'].coef_ != 0))}/{n_cot} cột)"
    rows.append(f"{ten} & km & {tham_so} & {num(r2, 3)} & - & - & - & {num(rt, 1)} & {cv_cells(m5_cv[name])} \\\\")
write_table("compact_comparison", tabular(
    "Mô hình & Thang & Tham số & $R^2$ train & $R^2$ hc & AIC & BIC & RMSE train & $R^2$ CV & RMSE CV (km) & MAE CV (km)",
    rows, "lcccccccccc"))

# ---------------------------------------------------------------------------------------------------------
# Bảng 4.2: chẩn đoán giả định
# ---------------------------------------------------------------------------------------------------------

m3_suv = smf.ols(metrics["M3"]["formula"].replace("C(car_body_type)", "C(car_body_type, Treatment('SUV'))"),
                 data=df).fit()
SE_KIEM_DINH = {"M1": "OLS, HC3, cụm (162)", "M2": "OLS, HC3, cụm (162)", "M3": "OLS, cụm (162)",
                "M4": "OLS, HC3, cụm (162)"}
rows = []
for m in ["M1", "M2", "M3", "M4", "M5"]:
    e = resid[m]
    if m == "M5":
        # Breusch–Pagan hồi quy bình phương phần dư lên các biến gốc của M5 (biến số + dummy bỏ một mức của
        # drivetrain, car_body_type, brand) và hệ số chặn: ma trận đủ hạng, khác với one-hot đầy đủ của Ridge.
        X5 = pd.get_dummies(df[FEATURES], columns=config.CATEGORICAL_FEATURES, drop_first=True, dtype=float)
        bp = diagnostics.breusch_pagan(e, np.column_stack([np.ones(len(e)), X5.to_numpy()]))["p_value"]
        vif_txt, se_txt = "-", "Không có SE (mô hình phạt)"
    else:
        bp = diagnostics.breusch_pagan(e, res[m].model.exog)["p_value"]
        v = diagnostics.diagnose(res[m])["max_vif"]
        vif_txt = {"M1": "1,0", "M2": num(v, 2), "M4": num(v, 1)}.get(m)
        if m == "M3":
            v_suv = diagnostics.diagnose(m3_suv)["max_vif"]
            vif_txt = f"{num(v, 1)} ({num(v_suv, 1)}*)"
        se_txt = SE_KIEM_DINH[m]
    jb = diagnostics.jarque_bera(e)
    ten = "M5 (Ridge)" if m == "M5" else m
    rows.append(f"{ten} & {num(durbin_watson(e), 2)} & {p2(bp)} & {f'{jb['stat']:.3g}'.replace('.', ',')} & "
                f"{p2(jb['p_value'])} & {num(jb['kurtosis'], 2)} & {vif_txt} & {se_txt} \\\\")
write_table("compact_diag", tabular(
    "Mô hình & DW & BP ($p$) & JB & JB ($p$) & Kurtosis & VIF max & Sai số chuẩn kiểm định", rows, "lccccccl"))

# ---------------------------------------------------------------------------------------------------------
# Bảng 4.3: hệ số và kiểm định M1, M2 theo ba cách tính sai số chuẩn
# ---------------------------------------------------------------------------------------------------------

r1, r1h, r1c = res["M1"], refit(res["M1"], "HC3"), refit(res["M1"], "cluster")
r2, r2h, r2c = res["M2"], refit(res["M2"], "HC3"), refit(res["M2"], "cluster")
PIN, LP, LE = config.BATTERY, "np.log(battery_kwh)", "np.log(efficiency_wh_km)"


def t_cell(r, h: str) -> tuple[str, str]:
    t = r.t_test(h)
    return f"$t={float(np.squeeze(t.tvalue)):.2f}$".replace(".", "{,}"), p2(float(t.pvalue))


def f_cell(r, h: str) -> tuple[str, str]:
    f = r.f_test(h)
    return f"$F={float(np.squeeze(f.fvalue)):.1f}$".replace(".", "{,}"), p2(float(f.pvalue))


H1, H2, HJ = f"{LP} = 1", f"{LE} = -1", f"{LP} = 1, {LE} = -1"
rows = [
    f"\\multirow{{2}}{{*}}{{M1 (km)}} & Hệ số chặn & {num(r1.params['Intercept'], 3)} & "
    f"{num(r1.bse['Intercept'], 3)} & {p2(r1.pvalues['Intercept'])} & - & - & - & - \\\\",
    f" & Pin (kWh), $H_0:\\beta_1=0$ & {num(r1.params[PIN], 3)} & {num(r1.bse[PIN], 3)} & {p2(r1.pvalues[PIN])} & "
    f"SE {num(r1h.bse[PIN], 3)} & {p2(r1h.pvalues[PIN])} & SE {num(r1c.bse[PIN], 3)} & {p2(r1c.pvalues[PIN])} \\\\",
    "\\midrule",
    f"\\multirow{{4}}{{*}}{{M2 (log)}} & Hệ số chặn & {num(r2.params['Intercept'], 3)} & "
    f"{num(r2.bse['Intercept'], 3)} & {p2(r2.pvalues['Intercept'])} & - & - & - & - \\\\",
    f" & $\\log(\\pin)$, $H_0:\\beta_1=1$ & {num(r2.params[LP], 3)} & {num(r2.bse[LP], 3)} & "
    f"{p2(float(r2.t_test(H1).pvalue))} & {' & '.join(t_cell(r2h, H1))} & {' & '.join(t_cell(r2c, H1))} \\\\",
    f" & $\\log(\\text{{tiêu thụ}})$, $H_0:\\beta_2=-1$ & {num(r2.params[LE], 3)} & {num(r2.bse[LE], 3)} & "
    f"{p2(float(r2.t_test(H2).pvalue))} & {' & '.join(t_cell(r2h, H2))} & {' & '.join(t_cell(r2c, H2))} \\\\",
    f" & Đồng thời $\\beta_1=1, \\beta_2=-1$ & - & - & {p2(float(r2.f_test(HJ).pvalue))} & "
    f"{' & '.join(f_cell(r2h, HJ))} & {' & '.join(f_cell(r2c, HJ))} \\\\",
]
write_table("compact_M1_M2", tabular(
    "Mô hình & Hệ số / Giả thuyết & Ước lượng & SE (OLS) & $p$ (OLS) & SE / $t,F$ (HC3) & $p$ (HC3) & "
    "SE / $t,F$ (cụm) & $p$ (cụm)", rows, "llrrrrrrr"))

# ---------------------------------------------------------------------------------------------------------
# Bảng 4.4: hệ số M3 theo OLS và theo cụm mẫu xe
# ---------------------------------------------------------------------------------------------------------

r3, r3c = res["M3"], refit(res["M3"], "cluster")
ci = r3c.conf_int()


def ten_m3(k: str) -> str:
    if k == "Intercept":
        return "Hệ số chặn (AWD, Coupe/Cabriolet)"
    if k.startswith("C(drivetrain)"):
        return "Dẫn động: " + k.split("T.")[1].rstrip("]")
    if k.startswith("C(car_body_type)"):
        return "Thân xe: " + k.split("T.")[1].rstrip("]")
    return TEN[k]


rows = []
for k in r3.params.index:
    b = r3.params[k]
    d = 3 if abs(b) < 0.2 else 2
    lo, hi = (f"{v:.{d}f}".replace(".", "{,}") for v in ci.loc[k])
    rows.append(f"{ten_m3(k)} & {num(b, 3)} & {num(r3.bse[k], 3)} & {p3(r3.pvalues[k])} & {num(r3c.bse[k], 3)} & "
                f"{p3(r3c.pvalues[k])} & $[{lo};\\ {hi}]$ \\\\")
write_table("compact_M3_coef", tabular(
    "Biến & Hệ số & SE (OLS) & $p$ (OLS) & SE (cụm) & $p$ (cụm) & KTC 95\\% (cụm)", rows, "lrrrrrc"))

# ---------------------------------------------------------------------------------------------------------
# Hình 4.2: phần dư theo dự đoán (LOWESS) và Q-Q plot của năm mô hình
# ---------------------------------------------------------------------------------------------------------

DIEM, DUONG = "#2a7f9e", "#d1495b"
TIEU_DE = {"M1": "M1 (Đơn)", "M2": "M2 (Log-log)", "M3": "M3 (Đa biến)", "M4": "M4 (Tương tác)", "M5": "M5 (Ridge)"}
fig, axes = plt.subplots(2, 5, figsize=(16, 5.5))
for j, m in enumerate(TIEU_DE):
    f, e = fitted[m], resid[m]
    ax = axes[0, j]
    ax.scatter(f, e, s=8, alpha=0.5, color=DIEM, edgecolor="none")
    ax.axhline(0, color="k", ls="--", lw=1)
    sm = lowess(e, f, frac=0.6, return_sorted=True)
    ax.plot(sm[:, 0], sm[:, 1], color=DUONG, lw=1.8, label="LOWESS")
    ax.set_title(TIEU_DE[m], fontweight="bold")
    ax.set_xlabel("Dự đoán log(range)" if m == "M2" else "Dự đoán (km)")
    ax = axes[1, j]
    z = (e - e.mean()) / e.std(ddof=1)
    (theo, sample), _ = stats.probplot(z, dist="norm")
    ax.scatter(theo, sample, s=8, alpha=0.5, color=DIEM, edgecolor="none")
    lim = [theo.min(), theo.max()]
    ax.plot(lim, lim, color=DUONG, lw=1.5, label="y = x")
    ax.set_xlabel("Phân vị N(0, 1)")
    for a in axes[:, j]:
        a.grid(True, alpha=0.3)
axes[0, 0].set_ylabel("Phần dư")
axes[1, 0].set_ylabel("Phần dư chuẩn hóa")
axes[0, 0].legend(fontsize=8)
axes[1, 0].legend(fontsize=8)
fig.tight_layout()
print("  ghi", export.save_figure(fig, "comparison", "diag_grid").relative_to(config.ROOT))
