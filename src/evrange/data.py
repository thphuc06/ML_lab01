"""Đọc, làm sạch và nạp dữ liệu. Chủ: TV1.

Luồng dữ liệu:
    data/raw/electric_vehicles_spec_2025.csv --load_raw--> clean --save_clean--> data/processed/ev_clean.csv
    Mọi notebook khác chỉ gọi load_clean().
"""

from pathlib import Path

import numpy as np
import pandas as pd

from evrange import config

# Cột bỏ đi và lý do (ghi vào chương 2)
DROP_COLUMNS = {
    "battery_type": "hằng số (mọi xe đều là Lithium-ion)",
    "fast_charge_port": "gần hằng số (476/478 xe là CCS)",
    "number_of_cells": "thiếu 202/478 giá trị, không dùng trong các mô hình",
    "segment": "gần trùng car_body_type (tiền tố J = SUV, N = van) và kích thước xe",
    "source_url": "đường dẫn nguồn, chỉ dùng để kiểm chứng, không mang thông tin dự đoán",
}

# Từ đầu tên model mà dòng xe cần thêm từ thứ hai mới phân biệt được
# (Tesla "Model 3" khác "Model Y", VW "ID. Buzz", Hyundai "IONIQ 5" khác "IONIQ 6", ...)
_TWO_TOKEN_PREFIXES = {"model", "id.", "ioniq", "vf", "ora", "romeo"}


def load_raw(path: Path = config.RAW_FILE) -> pd.DataFrame:
    """Đọc CSV gốc từ Kaggle, không sửa gì (478 dòng × 22 cột)."""
    return pd.read_csv(path)


def model_line(model: str) -> str:
    """Rút dòng xe từ tên phiên bản, ví dụ 'EQE 350 4MATIC' -> 'eqe', 'Model 3 Performance' -> 'model 3'."""
    tokens = model.lower().split()
    if not tokens:
        return ""
    if tokens[0] in _TWO_TOKEN_PREFIXES and len(tokens) > 1:
        return " ".join(tokens[:2])
    return tokens[0]


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Làm sạch dữ liệu gốc thành bảng dùng cho mọi mô hình.

    Các bước (lý do ghi ở chương 2):
        1. Đổi tên cột về tên chuẩn trong config.
        2. Điền tên model bị thiếu (1 xe, hãng firefly) bằng tên hãng; sửa ký tự lỗi mã hoá "N°".
        3. cargo_volume_l lưu dạng chữ (có giá trị "10 Banana Boxes") -> số, giá trị không đổi được thành NaN.
        4. Bỏ các cột trong DROP_COLUMNS.
        5. Bỏ dòng thiếu target hoặc thiếu biến chính (1 xe thiếu công suất sạc DC).
        6. Gộp kiểu thân xe hiếm (Cabriolet, Coupe) thành "Coupe/Cabriolet".
        7. Gộp hãng có ít hơn config.MIN_BRAND_COUNT xe vào "Other".
        8. Tạo cột mẫu xe config.GROUP_COL = hãng + dòng xe, để GroupKFold không đặt các phiên
           bản của cùng một mẫu xe vào cả train lẫn test.
        9. Tạo config.ID_COL (0..n-1).
    """
    df = raw.rename(columns=config.RAW_RENAME).copy()

    # 2. tên model
    df[config.NAME_COL] = df[config.NAME_COL].fillna(df[config.BRAND]).str.replace("�", "°", regex=False)
    df[config.NAME_COL] = df[config.NAME_COL].str.replace(r"\s+", " ", regex=True).str.strip()

    # 3. cột số lưu dạng chữ
    df[config.CARGO] = pd.to_numeric(df[config.CARGO], errors="coerce")

    # 4. bỏ cột
    df = df.drop(columns=list(DROP_COLUMNS))

    # 5. bỏ dòng thiếu biến chính
    core = [config.TARGET, *config.NUMERIC_FEATURES, *config.CATEGORICAL_FEATURES]
    df = df.dropna(subset=core)

    # 6. kiểu thân xe hiếm
    body_counts = df[config.BODY_TYPE].value_counts()
    rare_bodies = body_counts[body_counts < config.MIN_BODY_TYPE_COUNT].index
    df[config.BODY_TYPE] = df[config.BODY_TYPE].where(~df[config.BODY_TYPE].isin(rare_bodies), "Coupe/Cabriolet")

    # 8. mẫu xe (tính trước khi gộp hãng để không trộn dòng xe của các hãng khác nhau)
    df[config.GROUP_COL] = df[config.BRAND].str.lower() + " " + df[config.NAME_COL].map(model_line)

    # 7. hãng ít xe
    brand_counts = df[config.BRAND].value_counts()
    small = brand_counts[brand_counts < config.MIN_BRAND_COUNT].index
    df[config.BRAND] = df[config.BRAND].where(~df[config.BRAND].isin(small), config.OTHER)

    # 9. id
    df = df.reset_index(drop=True)
    df.insert(0, config.ID_COL, np.arange(len(df)))

    int_cols = [config.TARGET, config.TOP_SPEED, config.EFFICIENCY, config.SEATS, config.LENGTH, config.WIDTH, config.HEIGHT]
    df[int_cols] = df[int_cols].astype(int)
    return df


def save_clean(df: pd.DataFrame, path: Path = config.CLEAN_FILE) -> Path:
    """Ghi dữ liệu sạch ra data/processed/ev_clean.csv. Trả về đường dẫn đã ghi."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path


def load_clean(path: Path = config.CLEAN_FILE) -> pd.DataFrame:
    """Nạp dữ liệu sạch. Đây là hàm duy nhất các notebook mô hình dùng để lấy dữ liệu."""
    df = pd.read_csv(path)
    for col in [*config.CATEGORICAL_FEATURES, config.GROUP_COL, config.NAME_COL]:
        df[col] = df[col].astype(str)
    return df


def describe_cleaning(raw: pd.DataFrame, df: pd.DataFrame) -> pd.Series:
    """Tóm tắt thay đổi sau làm sạch (số dòng, cột, nhóm), dùng cho chương 2."""
    return pd.Series({
        "Số dòng gốc": len(raw),
        "Số cột gốc": raw.shape[1],
        "Số dòng sau làm sạch": len(df),
        "Số cột sau làm sạch": df.shape[1],
        "Số mẫu xe (nhóm)": df[config.GROUP_COL].nunique(),
        "Số hãng sau khi gộp": df[config.BRAND].nunique(),
    })
