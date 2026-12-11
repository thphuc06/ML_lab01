"""Lưu kết quả ra file để TV4, report và app dùng lại. Chủ: TV1.

Mỗi notebook mô hình phải sinh ra đủ các file liệt kê trong docs/quy_uoc.md mục 3.
Report chèn bảng và hình bằng \\inputtable và \\modelfig, nên không ai phải chép số tay.
"""

import json
import re
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from matplotlib.figure import Figure

from evrange import config
from evrange.cv import CVResult


def _to_builtin(obj: Any) -> Any:
    """Đổi kiểu numpy/pandas về kiểu Python để ghi JSON."""
    if isinstance(obj, dict):
        return {str(k): _to_builtin(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_builtin(v) for v in obj]
    if isinstance(obj, np.generic):
        return obj.item()
    if isinstance(obj, (pd.Series, np.ndarray)):
        return _to_builtin(obj.tolist())
    if isinstance(obj, float) and not np.isfinite(obj):
        return None
    return obj


def _write_json(data: dict, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_to_builtin(data), ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def save_metrics(
    model: str,
    owner: str,
    formula: str,
    target_scale: str,
    train: dict[str, float],
    cv_result: CVResult,
    key_coef: dict[str, str | float | None] | None = None,
    diagnostics: dict[str, float] | None = None,
    notes: str = "",
) -> Path:
    """Ghi results/metrics/<model>.json theo schema trong docs/quy_uoc.md.

    Args:
        model: "M1" … "M5" (hoặc "M5_ols" cho mô hình đối chứng).
        owner: "TV1" … "TV5".
        formula: công thức mô hình (chuỗi patsy hoặc mô tả).
        target_scale: "km" hoặc "log", thang dùng khi fit.
        train: {"r2", "adj_r2", "aic", "bic", "n_obs", "n_params"} trên toàn bộ dữ liệu.
        cv_result: kết quả cv.cross_validate(...).
        key_coef: {"name", "value", "ci_low", "ci_high"} của hệ số pin; "name" là chuỗi, ci_low và ci_high
            có thể là None với mô hình không có khoảng tin cậy (mô hình có phạt như M5).
        diagnostics: {"jarque_bera_p", "breusch_pagan_p", "max_vif"}.
    """
    if target_scale not in ("km", "log"):
        raise ValueError("target_scale phải là 'km' hoặc 'log'")
    data = {
        "model": model,
        "owner": owner,
        "formula": formula,
        "target_scale": target_scale,
        "n_obs": train.get("n_obs"),
        "n_params": train.get("n_params"),
        "train": {k: train.get(k) for k in ("r2", "adj_r2", "aic", "bic")},
        "cv": cv_result.summary(),
        "key_coef": key_coef,
        "diagnostics": diagnostics,
        "notes": notes,
    }
    return _write_json(data, config.METRICS_DIR / f"{model}.json")


def save_oof(model: str, cv_result: CVResult) -> Path:
    """Ghi dự đoán out-of-fold ra results/cv_predictions/<model>.csv."""
    path = config.CV_PRED_DIR / f"{model}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    cv_result.oof.to_csv(path, index=False)
    return path


# Số thập phân dạng 12.34 đứng riêng (không dính chữ như "ID.3", không thuộc chuỗi như "5.2.0").
_DECIMAL_POINT = re.compile(r"(?<![A-Za-z0-9.])(\d+)\.(\d+)(?![.\d])")


def _vn_decimal(tex: str) -> str:
    """Đổi dấu thập phân sang dấu phẩy theo chuẩn tiếng Việt (0.755 -> 0,755) trong thân bảng.

    Bỏ qua dòng \\begin{tabular}{...} vì đặc tả cột có độ dài như p{2.9cm}.
    """
    lines = tex.split("\n")
    return "\n".join(
        line if line.startswith("\\begin{tabular}") else _DECIMAL_POINT.sub(r"\1,\2", line) for line in lines
    )


def save_table_tex(
    df: pd.DataFrame,
    name: str,
    precision: int = 3,
    formatters: dict[str, str] | None = None,
    index: bool = True,
    column_format: str | None = None,
) -> Path:
    """Ghi bảng ra report/tables/<name>.tex dưới dạng tabular (booktabs).

    Chỉ ghi phần tabular, không có môi trường table, caption, label: người viết chương tự bọc bằng
    \\begin{table}...\\inputtable{<name>}...\\end{table}. Ký tự đặc biệt của LaTeX (như _) được escape.
    Số thập phân được ghi với dấu phẩy (0,755) theo chuẩn tiếng Việt của report.

    Args:
        precision: số chữ số thập phân mặc định cho cột số.
        formatters: định dạng riêng theo cột, ví dụ {"p_value": "{:.3g}"}.
        index: có in cột index hay không.
        column_format: căn cột kiểu LaTeX, ví dụ "lp{5cm}r" để cột chữ dài tự xuống dòng;
            mặc định l cho cột chữ, r cho cột số.
    """
    table = df if index else df.reset_index(drop=True)
    fmt = {c: f"{{:.{precision}f}}" for c in table.columns if pd.api.types.is_float_dtype(table[c])}
    fmt.update(formatters or {})
    styler = table.style.format(fmt, escape="latex", na_rep="")
    styler = styler.format_index(escape="latex", axis=0).format_index(escape="latex", axis=1)
    if not index:
        styler = styler.hide(axis="index")
    align = column_format or (
        ("l" if index else "") + "".join("r" if pd.api.types.is_numeric_dtype(t) else "l" for t in table.dtypes)
    )
    tex = _vn_decimal(styler.to_latex(hrules=True, column_format=align))

    path = config.TABLES_DIR / f"{name}.tex"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(tex, encoding="utf-8")
    return path


def save_figure(fig: Figure, subdir: str, name: str) -> Path:
    """Ghi hình ra report/figures/<subdir>/<name>.pdf (và .png để xem nhanh, dùng cho app/README).

    Ví dụ: save_figure(fig, "M1", "qq") -> report/figures/M1/qq.pdf
    """
    out_dir = config.FIGURES_DIR / subdir
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf = out_dir / f"{name}.pdf"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(out_dir / f"{name}.png", bbox_inches="tight", dpi=150)
    return pdf


def save_model(obj: Any, name: str, meta: dict[str, Any]) -> Path:
    """Lưu mô hình cho app vào results/models/<name>.pkl kèm <name>_meta.json.

    meta nên có: features (thứ tự, kiểu), min/max và các mức của từng biến trên dữ liệu train
    (để app cảnh báo ngoại suy), cv r2/rmse/mae, formula, target_scale.
    """
    config.MODELS_DIR.mkdir(parents=True, exist_ok=True)
    path = config.MODELS_DIR / f"{name}.pkl"
    joblib.dump(obj, path)
    _write_json(meta, config.MODELS_DIR / f"{name}_meta.json")
    return path


def load_model(name: str) -> tuple[Any, dict[str, Any]]:
    """Nạp lại (mô hình, meta) đã lưu bằng save_model. App backend dùng hàm này."""
    path = config.MODELS_DIR / f"{name}.pkl"
    if not path.exists():
        raise FileNotFoundError(f"Chưa có {path.relative_to(config.ROOT)}; chạy notebook của mô hình để lưu.")
    meta = json.loads((config.MODELS_DIR / f"{name}_meta.json").read_text(encoding="utf-8"))
    return joblib.load(path), meta


def load_all_metrics() -> pd.DataFrame:
    """Đọc mọi results/metrics/*.json thành một bảng phẳng, mỗi dòng một mô hình. TV4 dùng.

    Cột lồng nhau được trải phẳng, ví dụ "train.r2", "cv.rmse.mean", "key_coef.value".
    """
    records = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(config.METRICS_DIR.glob("*.json"))]
    if not records:
        return pd.DataFrame()
    return pd.json_normalize(records).set_index("model")
