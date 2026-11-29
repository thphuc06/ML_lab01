"""Đọc, làm sạch và nạp dữ liệu. Chủ: TV1.

Luồng dữ liệu:
    data/raw/<file gốc>.csv --load_raw--> clean --save_clean--> data/processed/ev_clean.csv
    Mọi notebook khác chỉ gọi load_clean().
"""

from pathlib import Path

import pandas as pd

from evrange import config


def load_raw(path: Path = config.RAW_FILE) -> pd.DataFrame:
    """Đọc CSV gốc từ Kaggle, không sửa gì.

    Returns:
        DataFrame đúng như file gốc (478 dòng × 22 cột theo báo cáo chọn dataset).
    """
    raise NotImplementedError("TODO(TV1)")


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Làm sạch dữ liệu gốc thành bảng dùng cho mọi mô hình.

    Các bước cần làm (ghi lý do từng bước vào chương 2):
        1. Đổi tên cột về tên chuẩn trong config (TARGET, BATTERY, EFFICIENCY, ...).
        2. Chuyển các cột số đang lưu dạng chữ về số.
        3. Xử lý dữ liệu thiếu (bỏ dòng hay điền, và vì sao).
        4. Bỏ cột hằng số, cột ID không mang thông tin.
        5. Gộp các hãng có ít xe vào nhóm "Other" (cột config.BRAND).
        6. Xử lý segment gần trùng với car_body_type.
        7. Tạo config.GROUP_COL (mẫu xe) để GroupKFold không để các phiên bản
           của cùng một mẫu xe rơi vào cả train lẫn test.
        8. Tạo config.ID_COL (0..n-1) để ghép dự đoán out-of-fold.

    Args:
        raw: kết quả của load_raw().

    Returns:
        DataFrame sạch, có đủ các cột trong config.NUMERIC_FEATURES,
        config.CATEGORICAL_FEATURES, TARGET, GROUP_COL, ID_COL.
    """
    raise NotImplementedError("TODO(TV1)")


def save_clean(df: pd.DataFrame, path: Path = config.CLEAN_FILE) -> Path:
    """Ghi dữ liệu sạch ra data/processed/ev_clean.csv. Trả về đường dẫn đã ghi."""
    raise NotImplementedError("TODO(TV1)")


def load_clean(path: Path = config.CLEAN_FILE) -> pd.DataFrame:
    """Nạp dữ liệu sạch. Đây là hàm duy nhất các notebook mô hình dùng để lấy dữ liệu.

    Cần bảo đảm kiểu dữ liệu đúng sau khi đọc lại từ CSV (cột phân loại là
    category hoặc str, cột số là float).
    """
    raise NotImplementedError("TODO(TV1)")
