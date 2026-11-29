"""Lưu kết quả ra file để TV4, report và app dùng lại. Chủ: TV1.

Mỗi notebook mô hình phải sinh ra đủ các file liệt kê trong docs/quy_uoc.md mục 3.
Report chèn bảng và hình bằng \\inputtable và \\modelfig, nên không ai phải chép số tay.
"""

from pathlib import Path
from typing import Any

import pandas as pd
from matplotlib.figure import Figure

from evrange.cv import CVResult


def save_metrics(
    model: str,
    owner: str,
    formula: str,
    target_scale: str,
    train: dict[str, float],
    cv_result: CVResult,
    key_coef: dict[str, float] | None = None,
    diagnostics: dict[str, float] | None = None,
    notes: str = "",
) -> Path:
    """Ghi results/metrics/<model>.json theo schema trong docs/quy_uoc.md.

    Args:
        model: "M1" … "M5" (hoặc "M5_ols" cho mô hình đối chứng).
        owner: "TV1" … "TV5".
        formula: công thức mô hình (chuỗi patsy hoặc mô tả).
        target_scale: "km" hoặc "log", thang dùng khi fit.
        train: kết quả diagnostics.fit_stats(res).
        cv_result: kết quả cv.cross_validate(...).
        key_coef: {"name", "value", "ci_low", "ci_high"} của hệ số pin.
        diagnostics: kết quả diagnostics.diagnose(res).
    """
    raise NotImplementedError("TODO(TV1)")


def save_oof(model: str, cv_result: CVResult) -> Path:
    """Ghi dự đoán out-of-fold ra results/cv_predictions/<model>.csv."""
    raise NotImplementedError("TODO(TV1)")


def save_table_tex(df: pd.DataFrame, name: str, float_format: str = "%.3f") -> Path:
    """Ghi bảng ra report/tables/<name>.tex dưới dạng tabular (booktabs).

    Chỉ ghi phần tabular, không có môi trường table, caption, label: người viết
    chương tự bọc bằng \\begin{table}...\\inputtable{<name>}...\\end{table}.
    """
    raise NotImplementedError("TODO(TV1)")


def save_figure(fig: Figure, subdir: str, name: str) -> Path:
    """Ghi hình ra report/figures/<subdir>/<name>.pdf (và .png để xem nhanh).

    Ví dụ: save_figure(fig, "M1", "qq") -> report/figures/M1/qq.pdf
    """
    raise NotImplementedError("TODO(TV1)")


def save_model(obj: Any, name: str, meta: dict[str, Any]) -> Path:
    """Lưu mô hình cho app vào results/models/<name>.pkl kèm <name>_meta.json.

    meta nên có: features (thứ tự, kiểu), min/max và các mức của từng biến trên
    dữ liệu train (để app cảnh báo ngoại suy), cv r2/rmse/mae, formula, target_scale.
    """
    raise NotImplementedError("TODO(TV1)")


def load_model(name: str) -> tuple[Any, dict[str, Any]]:
    """Nạp lại (mô hình, meta) đã lưu bằng save_model. App backend dùng hàm này."""
    raise NotImplementedError("TODO(TV1)")


def load_all_metrics() -> pd.DataFrame:
    """Đọc mọi results/metrics/*.json thành một bảng, mỗi dòng một mô hình. TV4 dùng."""
    raise NotImplementedError("TODO(TV1)")
