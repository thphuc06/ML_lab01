"""Regenerate the report figures with English labels for the English report (report_en/).

The Vietnamese report (report/) uses figures whose axis labels, legends and titles are in Vietnamese. This
script redraws the same figures from the same data and computations, with the same style, figure sizes and
savefig settings, and changes only the human-readable text (English wording, decimal point instead of
decimal comma). The plotting code is copied from where each original figure is produced:

    eda/range_hist, eda/corr, eda/scatter_top,
    eda/box_drivetrain_body           notebooks/02_eda.ipynb
    M1/scatter_fit                     notebooks/M1_simple.ipynb
    M4/slopes                          notebooks/M4_interaction.ipynb
    comparison/battery_coef            notebooks/90_comparison.ipynb      (reads results/metrics/*.json)
    comparison/diag_grid               scripts/make_compact_tables.py    (refits M1-M4 and the M5 Ridge)
    adam/loss_curves                   notebooks/91_appendix_adam.ipynb

comparison/cv_metrics has no Vietnamese text and is not redrawn.

Each figure is written to report_en/figures/<subdir>/<name>.pdf and .png (same file names as in
report/figures/). Nothing outside report_en/figures/ is written; evrange.config.LABELS (Vietnamese) is
not used, the English labels are defined in LABELS_EN below.

Run from the repository root (takes well under a minute; the Adam/GD runs are the slowest part):

    python scripts/make_figures_en.py

Requires the project package to be importable (pip install -e .) and the data/results files produced by the
notebooks: data/processed/ev_clean.csv and results/metrics/*.json.
"""

from __future__ import annotations

import json
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf
from matplotlib.figure import Figure
from scipy import stats
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from statsmodels.nonparametric.smoothers_lowess import lowess

from evrange import config, data

sys.stdout.reconfigure(encoding="utf-8")

OUT_DIR = config.ROOT / "report_en" / "figures"

# English display names and units (replaces config.LABELS, which is Vietnamese)
LABELS_EN = {
    config.TARGET: ("Range", "km"),
    config.BATTERY: ("Battery capacity", "kWh"),
    config.EFFICIENCY: ("Energy consumption", "Wh/km"),
    config.TOP_SPEED: ("Top speed", "km/h"),
    config.ACCEL: ("0–100 km/h acceleration", "s"),
    config.FAST_CHARGE: ("DC fast-charging power", "kW"),
    config.SEATS: ("Seats", None),
    config.LENGTH: ("Length", "mm"),
    config.WIDTH: ("Width", "mm"),
    config.HEIGHT: ("Height", "mm"),
    config.TORQUE: ("Torque", "Nm"),
    config.TOWING: ("Towing capacity", "kg"),
    config.CARGO: ("Cargo volume", "L"),
    config.DRIVETRAIN: ("Drivetrain", None),
    config.BODY_TYPE: ("Body type", None),
    config.BRAND: ("Brand", None),
}


def L(col: str, with_unit: bool = True) -> str:
    """English display label of a column, e.g. 'Battery capacity (kWh)' (same rule as config.label)."""
    name, unit = LABELS_EN.get(col, (col, None))
    return f"{name} ({unit})" if with_unit and unit else name


def save_figure(fig: Figure, subdir: str, name: str) -> None:
    """Same savefig settings as evrange.export.save_figure, but under report_en/figures/."""
    out_dir = OUT_DIR / subdir
    out_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_dir / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(out_dir / f"{name}.png", bbox_inches="tight", dpi=150)
    plt.close(fig)
    print(f"  wrote {(out_dir / name).relative_to(config.ROOT).as_posix()}.pdf/.png")


def seaborn_style() -> None:
    """Style of the notebooks that call sns.set_theme (EDA, M1, M4, comparison)."""
    mpl.rcdefaults()
    sns.set_theme(style="whitegrid", context="notebook")


def matplotlib_style() -> None:
    """Plain matplotlib defaults (make_compact_tables.py and the Adam appendix do not use seaborn)."""
    mpl.rcdefaults()


df = data.load_clean()


# ---------------------------------------------------------------------------------------------------------
# EDA (notebooks/02_eda.ipynb)
# ---------------------------------------------------------------------------------------------------------


def eda_figures() -> None:
    seaborn_style()
    y = df[config.TARGET]

    # range_hist
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
    sns.histplot(y, bins=30, kde=True, ax=axes[0], color="#2a7f9e")
    axes[0].axvline(y.mean(), color="k", ls="--", lw=1, label=f"mean {y.mean():.0f}")
    axes[0].axvline(y.median(), color="#d1495b", ls=":", lw=1.5, label=f"median {y.median():.0f}")
    axes[0].set(xlabel=L(config.TARGET), ylabel="Number of cars", title="range_km")
    # The original uses the default loc="best", which put the legend in the upper left; the shorter English
    # labels make "best" move it to the upper right (onto the bars), so the original position is pinned here.
    axes[0].legend(loc="upper left")
    sns.histplot(np.log(y), bins=30, kde=True, ax=axes[1], color="#66a182")
    axes[1].set(xlabel="log(range_km)", ylabel="Number of cars", title="log(range_km)")
    fig.tight_layout()
    save_figure(fig, "eda", "range_hist")

    # corr
    num_cols = config.NUMERIC_FEATURES + config.EXTRA_NUMERIC_FEATURES
    corr_cols = [config.TARGET] + num_cols
    corr = df[corr_cols].corr()
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    fig, ax = plt.subplots(figsize=(8.5, 7))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, square=True,
                cbar_kws={"shrink": 0.7}, annot_kws={"size": 8}, ax=ax)
    ax.set_xticklabels([L(c, False) for c in corr_cols], rotation=45, ha="right")
    ax.set_yticklabels([L(c, False) for c in corr_cols], rotation=0)
    fig.tight_layout()
    save_figure(fig, "eda", "corr")

    # scatter_top: the four numeric model features most correlated (in absolute value) with range
    corr_target = corr[config.TARGET].drop(config.TARGET).sort_values(key=np.abs, ascending=False)
    top = [c for c in corr_target.index if c in config.NUMERIC_FEATURES][:4]
    fig, axes = plt.subplots(2, 2, figsize=(10, 7.5))
    for ax, col in zip(axes.ravel(), top):
        sns.regplot(data=df, x=col, y=config.TARGET, ax=ax, scatter_kws={"s": 14, "alpha": 0.6},
                    line_kws={"color": "#d1495b"}, ci=None)
        ax.set(xlabel=L(col), ylabel=L(config.TARGET), title=f"r = {corr.loc[col, config.TARGET]:.2f}")
    fig.tight_layout()
    save_figure(fig, "eda", "scatter_top")

    # box_drivetrain_body (n: number of cars in each group)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1, 2.2]})
    order_dt = df.groupby(config.DRIVETRAIN)[config.TARGET].median().sort_values().index
    sns.boxplot(data=df, x=config.DRIVETRAIN, y=config.TARGET, order=order_dt, ax=axes[0], color="#a3c4dc")
    axes[0].set(xlabel=L(config.DRIVETRAIN), ylabel=L(config.TARGET))
    cnt_dt = df[config.DRIVETRAIN].value_counts()
    axes[0].set_xticks(range(len(order_dt)), [f"{k}\n(n={cnt_dt[k]})" for k in order_dt])
    order_body = df.groupby(config.BODY_TYPE)[config.TARGET].median().sort_values().index
    sns.boxplot(data=df, x=config.BODY_TYPE, y=config.TARGET, order=order_body, ax=axes[1], color="#c5dfc4")
    axes[1].set(xlabel=L(config.BODY_TYPE), ylabel="")
    cnt_body = df[config.BODY_TYPE].value_counts()
    axes[1].set_xticks(range(len(order_body)), [f"{k}\n(n={cnt_body[k]})" for k in order_body])
    axes[1].tick_params(axis="x", rotation=25)
    fig.tight_layout()
    save_figure(fig, "eda", "box_drivetrain_body")


# ---------------------------------------------------------------------------------------------------------
# M1 (notebooks/M1_simple.ipynb): data, regression line and 95% prediction interval
# ---------------------------------------------------------------------------------------------------------


def m1_scatter_fit() -> None:
    seaborn_style()
    res = smf.ols(f"{config.TARGET} ~ {config.BATTERY}", data=df).fit()
    grid = pd.DataFrame({config.BATTERY: np.linspace(df[config.BATTERY].min(), df[config.BATTERY].max(), 200)})
    band = res.get_prediction(grid).summary_frame(alpha=0.05)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.scatterplot(data=df, x=config.BATTERY, y=config.TARGET, hue=config.BODY_TYPE, s=18, alpha=0.75, ax=ax)
    ax.plot(grid[config.BATTERY], band["mean"], color="k", lw=1.5, label="regression line")
    ax.fill_between(grid[config.BATTERY], band["obs_ci_lower"], band["obs_ci_upper"], color="grey", alpha=0.18,
                    label="95% prediction interval")
    ax.set(xlabel=L(config.BATTERY), ylabel=L(config.TARGET))
    ax.legend(fontsize=8, ncol=2)
    fig.tight_layout()
    save_figure(fig, "M1", "scatter_fit")


# ---------------------------------------------------------------------------------------------------------
# M4 (notebooks/M4_interaction.ipynb): battery slope by body type and drivetrain
# ---------------------------------------------------------------------------------------------------------


def m4_slopes() -> None:
    seaborn_style()
    PIN = f"center({config.BATTERY})"
    THAN_XE = f"C({config.BODY_TYPE}, Treatment('SUV'))"
    DAN_DONG = f"C({config.DRIVETRAIN}, Treatment('AWD'))"
    numeric = [f for f in config.APP_FEATURES if f in config.NUMERIC_FEATURES]
    numeric_khac_pin = [f for f in numeric if f != config.BATTERY]
    categorical = [f"C({f})" for f in config.APP_FEATURES if f in config.CATEGORICAL_FEATURES]
    FORMULA_M3 = f"{config.TARGET} ~ " + " + ".join(numeric + categorical)
    FORMULA = (
        f"{config.TARGET} ~ {PIN} + " + " + ".join(numeric_khac_pin)
        + f" + {DAN_DONG} + {THAN_XE} + {PIN}:{THAN_XE} + {PIN}:{DAN_DONG}"
    )
    res = smf.ols(FORMULA, data=df).fit()
    res_m3 = smf.ols(FORMULA_M3, data=df).fit()
    res_cluster = smf.ols(FORMULA, data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df[config.GROUP_COL]}, use_t=True)
    ten_he_so = list(res.params.index)

    def to_hop_do_doc(trong_so_than: dict[str, float], trong_so_dan: dict[str, float]) -> pd.Series:
        # linear combination: main battery coefficient + weight x matching interaction coefficient
        v = pd.Series(0.0, index=ten_he_so)
        v[PIN] = 1.0
        for muc, w in trong_so_than.items():
            if muc != "SUV":
                v[f"{PIN}:{THAN_XE}[T.{muc}]"] += w
        for muc, w in trong_so_dan.items():
            if muc != "AWD":
                v[f"{PIN}:{DAN_DONG}[T.{muc}]"] += w
        return v

    def uoc_luong(v: pd.Series) -> dict[str, float]:
        t = res.t_test(v.to_numpy())
        lo, hi = t.conf_int(alpha=0.05)[0]
        lo_cl, hi_cl = res_cluster.t_test(v.to_numpy()).conf_int(alpha=0.05)[0]
        return {"slope": float(t.effect[0]), "ci_low": lo, "ci_high": hi, "ci_cl_low": lo_cl, "ci_cl_high": hi_cl}

    so_xe_than = df[config.BODY_TYPE].value_counts()
    so_xe_dan = df[config.DRIVETRAIN].value_counts()
    dong = []
    for muc in so_xe_than.index:
        dong.append({"group": f"Body type: {muc}", "n": so_xe_than[muc], **uoc_luong(to_hop_do_doc({muc: 1}, {}))})
    for muc in so_xe_dan.index:
        dong.append({"group": f"Drivetrain: {muc}", "n": so_xe_dan[muc], **uoc_luong(to_hop_do_doc({}, {muc: 1}))})
    MEAN_ROW = "Average slope (all data)"
    v_trung_binh = to_hop_do_doc((so_xe_than / len(df)).to_dict(), (so_xe_dan / len(df)).to_dict())
    dong.append({"group": MEAN_ROW, "n": len(df), **uoc_luong(v_trung_binh)})
    do_doc = pd.DataFrame(dong).set_index("group")

    res_m1 = smf.ols(f"{config.TARGET} ~ {config.BATTERY}", data=df).fit()
    moc = {"M1": res_m1.params[config.BATTERY], "M3": res_m3.params[config.BATTERY]}

    # One point per group (slope); thick segment: 95% CI with conventional SE; thin light segment: 95% CI with
    # cluster-robust SE by car model. Blue: body type (for AWD), red: drivetrain (for SUV).
    ve = do_doc.drop(index=MEAN_ROW).sort_values("slope")
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for y, (nhom, hang) in enumerate(ve.iterrows()):
        mau = "#2a7f9e" if nhom.startswith("Body type") else "#d1495b"
        ax.plot([hang["ci_cl_low"], hang["ci_cl_high"]], [y, y], color=mau, lw=0.8, alpha=0.45)
        ax.plot([hang["ci_low"], hang["ci_high"]], [y, y], color=mau, lw=2.2)
        ax.plot(hang["slope"], y, "o", color=mau, ms=5)
    ax.set_yticks(range(len(ve)), [f"{n} (n={s})" for n, s in zip(ve.index, ve["n"])])
    for ten, gt, kieu in [("M1", moc["M1"], "--"), ("M3", moc["M3"], ":")]:
        ax.axvline(gt, color="k", ls=kieu, lw=1, label=f"battery coefficient of {ten} ({gt:.2f})")
    ax.axvline(do_doc.loc[MEAN_ROW, "slope"], color="grey", lw=1, label="average slope of M4")
    ax.plot([], [], color="k", lw=2.2, label="95% CI (conventional standard errors)")
    ax.plot([], [], color="k", lw=0.8, alpha=0.45, label="95% CI (cluster-robust standard errors by car model)")
    ax.set(xlabel="Battery slope (km/kWh)", ylabel="")
    ax.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False)
    fig.tight_layout()
    save_figure(fig, "M4", "slopes")


# ---------------------------------------------------------------------------------------------------------
# Comparison (notebooks/90_comparison.ipynb): battery coefficient of each model with 95% CI
# ---------------------------------------------------------------------------------------------------------


def comparison_battery_coef() -> None:
    seaborn_style()
    import re

    MO_HINH_DU_KIEN = ["M1", "M2", "M3", "M4", "M5"]

    def thu_tu(ten: str) -> tuple:
        khop = re.fullmatch(r"M(\d+)(.*)", ten)
        return (int(khop.group(1)), khop.group(2)) if khop else (99, ten)

    oof = {p.stem for p in config.CV_PRED_DIR.glob("*.csv")}
    ket_qua = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in config.METRICS_DIR.glob("*.json")}
    MO_HINH = sorted(oof | set(ket_qua), key=thu_tu)
    CO_JSON = [m for m in MO_HINH if m in ket_qua]
    _BANG_MAU = sns.color_palette("tab10", 10)
    MAU = {m: _BANG_MAU[i % 10] for i, m in enumerate(MO_HINH_DU_KIEN + [m for m in MO_HINH if m not in MO_HINH_DU_KIEN])}

    he_so_pin = []
    for m in CO_JSON:
        kq = ket_qua[m]
        kc = kq.get("key_coef") or {}
        if kc.get("value") is None:
            continue
        gia_tri = np.array([kc["value"], kc.get("ci_low", np.nan), kc.get("ci_high", np.nan)], dtype=float)
        converted = False
        if kq.get("target_scale") == "log":   # elasticity -> km/kWh at the sample means
            gia_tri = gia_tri * df[config.TARGET].mean() / df[config.BATTERY].mean()
            converted = True
        he_so_pin.append({"model": m, "coef": gia_tri[0], "ci_low": gia_tri[1], "ci_high": gia_tri[2],
                          "converted": converted})
    he_so_pin = pd.DataFrame(he_so_pin)
    if he_so_pin.empty:
        print("  no key_coef in results/metrics/*.json; battery_coef skipped")
        return

    fig, ax = plt.subplots(figsize=(6.5, 0.5 * len(he_so_pin) + 1.5))
    for i, hang in he_so_pin.iloc[::-1].reset_index(drop=True).iterrows():
        mau = MAU.get(hang["model"], "k")
        if not np.isnan(hang["ci_low"]):
            ax.plot([hang["ci_low"], hang["ci_high"]], [i, i], color=mau, lw=2)
        ax.plot(hang["coef"], i, "o", color=mau, ms=7)
    # models whose coefficient was converted (log scale) are marked with * on the label
    nhan = [m + ("*" if c else "") for m, c in zip(he_so_pin["model"], he_so_pin["converted"])]
    ax.set_yticks(range(len(he_so_pin)), nhan[::-1])
    chu_thich = "\n* converted from the elasticity at the sample means" if any(n.endswith("*") for n in nhan) else ""
    ax.set(xlabel="Battery coefficient (km/kWh) with 95% CI" + chu_thich, ylabel="")
    fig.tight_layout()
    save_figure(fig, "comparison", "battery_coef")


# ---------------------------------------------------------------------------------------------------------
# Comparison (scripts/make_compact_tables.py): residuals vs fitted (LOWESS) and Q-Q plots of the five models
# ---------------------------------------------------------------------------------------------------------


def comparison_diag_grid() -> None:
    matplotlib_style()
    metrics = {m: json.loads((config.METRICS_DIR / f"{m}.json").read_text(encoding="utf-8"))
               for m in ["M1", "M2", "M3", "M4", "M5"]}
    res = {m: smf.ols(metrics[m]["formula"], data=df).fit() for m in ["M1", "M2", "M3", "M4"]}

    # M5: Ridge with the same pipeline and alpha grid as the M5 notebook (alpha chosen by GroupKFold, 4 folds by
    # car model). Only the full-data Ridge fit is needed for this figure (no nested CV, no Lasso).
    RIDGE_ALPHAS = np.logspace(-2, 4, 31)
    FEATURES = config.NUMERIC_FEATURES + config.CATEGORICAL_FEATURES
    pre = ColumnTransformer([
        ("num", StandardScaler(), config.NUMERIC_FEATURES),
        ("cat", OneHotEncoder(handle_unknown="ignore"), config.CATEGORICAL_FEATURES),
    ])
    splits = list(GroupKFold(n_splits=4).split(df, groups=df[config.GROUP_COL]))
    search = GridSearchCV(Pipeline([("preprocess", pre), ("regressor", Ridge())]),
                          {"regressor__alpha": RIDGE_ALPHAS}, cv=splits,
                          scoring="neg_root_mean_squared_error", error_score="raise")
    ridge = search.fit(df[FEATURES], df[config.TARGET]).best_estimator_
    y = df[config.TARGET].to_numpy()

    fitted = {m: r.fittedvalues.to_numpy() for m, r in res.items()}
    resid = {m: r.resid.to_numpy() for m, r in res.items()}
    fitted["M5"] = ridge.predict(df[FEATURES])
    resid["M5"] = y - fitted["M5"]

    DIEM, DUONG = "#2a7f9e", "#d1495b"
    TIEU_DE = {"M1": "M1 (Simple)", "M2": "M2 (Log-log)", "M3": "M3 (Multiple)", "M4": "M4 (Interaction)",
               "M5": "M5 (Ridge)"}
    fig, axes = plt.subplots(2, 5, figsize=(16, 5.5))
    for j, m in enumerate(TIEU_DE):
        f, e = fitted[m], resid[m]
        ax = axes[0, j]
        ax.scatter(f, e, s=8, alpha=0.5, color=DIEM, edgecolor="none")
        ax.axhline(0, color="k", ls="--", lw=1)
        sm = lowess(e, f, frac=0.6, return_sorted=True)
        ax.plot(sm[:, 0], sm[:, 1], color=DUONG, lw=1.8, label="LOWESS")
        ax.set_title(TIEU_DE[m], fontweight="bold")
        ax.set_xlabel("Fitted log(range)" if m == "M2" else "Fitted (km)")
        ax = axes[1, j]
        z = (e - e.mean()) / e.std(ddof=1)
        (theo, sample), _ = stats.probplot(z, dist="norm")
        ax.scatter(theo, sample, s=8, alpha=0.5, color=DIEM, edgecolor="none")
        lim = [theo.min(), theo.max()]
        ax.plot(lim, lim, color=DUONG, lw=1.5, label="y = x")
        ax.set_xlabel("Theoretical quantiles N(0, 1)")
        for a in axes[:, j]:
            a.grid(True, alpha=0.3)
    axes[0, 0].set_ylabel("Residual")
    axes[1, 0].set_ylabel("Standardized residual")
    axes[0, 0].legend(fontsize=8)
    axes[1, 0].legend(fontsize=8)
    fig.tight_layout()
    save_figure(fig, "comparison", "diag_grid")


# ---------------------------------------------------------------------------------------------------------
# Appendix B (notebooks/91_appendix_adam.ipynb): GD / Adam / AdamW loss curves for M1
# ---------------------------------------------------------------------------------------------------------


def adam_loss_curves() -> None:
    matplotlib_style()
    x = df[config.BATTERY].to_numpy(dtype=float)
    y = df[config.TARGET].to_numpy(dtype=float)
    n = len(y)

    X_raw = np.column_stack([np.ones(n), x])
    b_ols = np.linalg.solve(X_raw.T @ X_raw, X_raw.T @ y)
    mx, sx, my, sy = x.mean(), x.std(), y.mean(), y.std()
    X_std = np.column_stack([np.ones(n), (x - mx) / sx])
    y_std = (y - my) / sy

    def loss(X, yy, w):
        r = yy - X @ w
        return 0.5 * np.mean(r**2)

    def grad(X, yy, w):
        return -X.T @ (yy - X @ w) / len(yy)

    def run(X, yy, kind, lr, n_iter, beta1=0.9, beta2=0.999, eps=1e-8, wd=0.0):
        """GD / Adam / AdamW from w = 0, full batch every iteration. Returns the final w and the loss history."""
        w, m, v = np.zeros(X.shape[1]), np.zeros(X.shape[1]), np.zeros(X.shape[1])
        hist = np.empty(n_iter)
        with np.errstate(over="ignore", invalid="ignore"):
            for t in range(1, n_iter + 1):
                g = grad(X, yy, w)
                if kind == "gd":
                    w = w - lr * g
                else:
                    m = beta1 * m + (1 - beta1) * g
                    v = beta2 * v + (1 - beta2) * g**2
                    m_hat, v_hat = m / (1 - beta1**t), v / (1 - beta2**t)
                    w = w - lr * m_hat / (np.sqrt(v_hat) + eps)
                    if kind == "adamw":
                        w = w - lr * wd * w
                hist[t - 1] = loss(X, yy, w)
        return w, hist

    L_raw = loss(X_raw, y, b_ols)
    L_std = loss(X_std, y_std, np.linalg.lstsq(X_std, y_std, rcond=None)[0])

    N_RAW, N_STD = 50_000, 3_000
    runs_raw = {
        "GD, lr = 3e-4": dict(kind="gd", lr=3e-4),
        "GD, lr = 3.5e-4 (> 2/λ_max)": dict(kind="gd", lr=3.5e-4),
        "Adam, lr = 0.1": dict(kind="adam", lr=0.1),
    }
    runs_std = {
        "GD, lr = 0.1": dict(kind="gd", lr=0.1),
        "Adam, lr = 0.001": dict(kind="adam", lr=0.001),
        "Adam, lr = 0.01": dict(kind="adam", lr=0.01),
        "Adam, lr = 0.1": dict(kind="adam", lr=0.1),
        "AdamW, lr = 0.01, λ = 0.01": dict(kind="adamw", lr=0.01, wd=0.01),
    }
    out_raw = {k: run(X_raw, y, n_iter=N_RAW, **kw) for k, kw in runs_raw.items()}
    out_std = {k: run(X_std, y_std, n_iter=N_STD, **kw) for k, kw in runs_std.items()}

    MAU = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]   # fixed order
    NET = ["-", "--", "-.", ":", (0, (5, 1, 1, 1))]                 # line styles, readable in black and white
    SAN = 1e-16                                                     # floor for a loss equal to the OLS loss

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.9))
    for ax, out, L_star, tieu_de in [
        (axes[0], out_raw, L_raw, "(a) Original scale (kWh, km)"),
        (axes[1], out_std, L_std, "(b) Standardized x, y"),
    ]:
        for i, (k, (_, h)) in enumerate(out.items()):
            gap = (h - L_star) / L_star
            gap = np.where(np.isfinite(gap), np.clip(gap, SAN, 1e6), np.nan)
            ax.plot(np.arange(1, len(h) + 1), gap, color=MAU[i], ls=NET[i], lw=1.8, label=k)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_ylim(SAN / 2, 1e3)
        ax.set_xlabel("Iteration")
        ax.set_title(tieu_de, fontsize=10, loc="left")
        ax.grid(True, which="major", color="#e5e5e5", lw=0.6)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.legend(fontsize=7.5, frameon=False, loc="lower left")
    axes[0].set_ylabel("(Loss − OLS loss) / OLS loss")
    fig.tight_layout()
    save_figure(fig, "adam", "loss_curves")


if __name__ == "__main__":
    print(f"Writing English figures to {OUT_DIR.relative_to(config.ROOT).as_posix()}/")
    eda_figures()
    m1_scatter_fit()
    m4_slopes()
    comparison_battery_coef()
    comparison_diag_grid()
    adam_loss_curves()
    print("Done.")
