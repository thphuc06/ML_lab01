"""Hằng số dùng chung: đường dẫn, seed, tên cột. Chủ: TV1.

Mọi notebook và app đọc đường dẫn và tên cột từ đây, không ghi cứng trong notebook.
"""

from pathlib import Path

# --- Đường dẫn ---------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[2]

DATA_RAW_DIR = ROOT / "data" / "raw"
DATA_PROCESSED_DIR = ROOT / "data" / "processed"
RAW_FILE = DATA_RAW_DIR / "electric_vehicles_spec_2025.csv"
CLEAN_FILE = DATA_PROCESSED_DIR / "ev_clean.csv"

RESULTS_DIR = ROOT / "results"
METRICS_DIR = RESULTS_DIR / "metrics"
CV_PRED_DIR = RESULTS_DIR / "cv_predictions"
MODELS_DIR = RESULTS_DIR / "models"

REPORT_DIR = ROOT / "report"
FIGURES_DIR = REPORT_DIR / "figures"
TABLES_DIR = REPORT_DIR / "tables"

# --- Đánh giá ----------------------------------------------------------------
SEED = 42
N_SPLITS = 5

# --- Tiền xử lý ----------------------------------------------------------------
MIN_BRAND_COUNT = 5      # hãng có ít hơn số xe này gộp vào "Other"
MIN_BODY_TYPE_COUNT = 10  # kiểu thân xe hiếm hơn ngưỡng này gộp lại (Cabriolet, Coupe)
OTHER = "Other"

# --- Tên cột chuẩn ------------------------------------------------------------
# data.clean() đổi tên cột gốc về các tên dưới đây; mọi mô hình viết công thức theo tên này.
TARGET = "range_km"
ID_COL = "row_id"          # chỉ số dòng ổn định (0..n-1), dùng để ghép dự đoán out-of-fold
GROUP_COL = "model_group"  # mẫu xe (hãng + dòng xe), dùng cho GroupKFold
NAME_COL = "model"         # tên phiên bản xe (để hiển thị)

BATTERY = "battery_kwh"            # dung lượng pin (kWh)
EFFICIENCY = "efficiency_wh_km"    # mức tiêu thụ điện (Wh/km)
TOP_SPEED = "top_speed_kmh"        # tốc độ tối đa (km/h)
ACCEL = "accel_0_100_s"            # thời gian tăng tốc 0–100 km/h (s)
FAST_CHARGE = "fast_charge_kw"     # công suất sạc nhanh DC trung bình phiên sạc 10–80% (kW), không phải công suất đỉnh
SEATS = "seats"                    # số chỗ
LENGTH = "length_mm"               # chiều dài xe (mm)
DRIVETRAIN = "drivetrain"          # kiểu dẫn động: AWD, FWD, RWD
BODY_TYPE = "car_body_type"        # kiểu thân xe (đã gộp loại hiếm)
BRAND = "brand"                    # hãng (đã gộp hãng ít xe vào "Other")

# Cột phụ: có trong dữ liệu sạch nhưng còn giá trị thiếu; dùng thì tự xử lý thiếu (ví dụ M5).
TORQUE = "torque_nm"
TOWING = "towing_capacity_kg"
CARGO = "cargo_volume_l"
WIDTH = "width_mm"
HEIGHT = "height_mm"

# Tên cột gốc trong file Kaggle -> tên chuẩn
RAW_RENAME = {
    "battery_capacity_kWh": BATTERY,
    "efficiency_wh_per_km": EFFICIENCY,
    "acceleration_0_100_s": ACCEL,
    "fast_charging_power_kw_dc": FAST_CHARGE,
}

NUMERIC_FEATURES = [BATTERY, EFFICIENCY, TOP_SPEED, ACCEL, FAST_CHARGE, SEATS, LENGTH]
CATEGORICAL_FEATURES = [DRIVETRAIN, BODY_TYPE, BRAND]
EXTRA_NUMERIC_FEATURES = [WIDTH, HEIGHT, TORQUE, TOWING, CARGO]

# 8 biến người dùng tự nhập được trong app (M3)
APP_FEATURES = [BATTERY, TOP_SPEED, ACCEL, FAST_CHARGE, SEATS, LENGTH, DRIVETRAIN, BODY_TYPE]

# Nhãn tiếng Việt và đơn vị, dùng cho hình, bảng và app
LABELS = {
    TARGET: ("Quãng đường", "km"),
    BATTERY: ("Dung lượng pin", "kWh"),
    EFFICIENCY: ("Mức tiêu thụ điện", "Wh/km"),
    TOP_SPEED: ("Tốc độ tối đa", "km/h"),
    ACCEL: ("Tăng tốc 0–100 km/h", "s"),
    FAST_CHARGE: ("Công suất sạc nhanh DC", "kW"),
    SEATS: ("Số chỗ", None),
    LENGTH: ("Chiều dài", "mm"),
    WIDTH: ("Chiều rộng", "mm"),
    HEIGHT: ("Chiều cao", "mm"),
    TORQUE: ("Mô-men xoắn", "Nm"),
    TOWING: ("Khả năng kéo", "kg"),
    CARGO: ("Thể tích khoang hành lý", "L"),
    DRIVETRAIN: ("Kiểu dẫn động", None),
    BODY_TYPE: ("Kiểu thân xe", None),
    BRAND: ("Hãng", None),
}


def label(col: str, with_unit: bool = True) -> str:
    """Nhãn hiển thị của một cột, ví dụ 'Dung lượng pin (kWh)'."""
    name, unit = LABELS.get(col, (col, None))
    return f"{name} ({unit})" if with_unit and unit else name
