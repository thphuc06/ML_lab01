"""Hằng số dùng chung: đường dẫn, seed, tên cột. Chủ: TV1.

Mọi notebook và app đọc đường dẫn và tên cột từ đây, không ghi cứng trong notebook.
"""

from pathlib import Path

# --- Đường dẫn ---------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[2]

DATA_RAW_DIR = ROOT / "data" / "raw"
DATA_PROCESSED_DIR = ROOT / "data" / "processed"
RAW_FILE = DATA_RAW_DIR / "TODO_ten_file_goc.csv"  # TODO(TV1): sửa sau khi tải từ Kaggle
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

# --- Tên cột chuẩn ------------------------------------------------------------
# data.clean() phải đổi tên cột gốc về đúng các tên dưới đây, để mọi mô hình
# viết công thức giống nhau. TODO(TV1): đối chiếu với tên cột thật, sửa nếu cần
# và báo cả nhóm.
TARGET = "range_km"
ID_COL = "row_id"          # chỉ số dòng ổn định, dùng để ghép dự đoán out-of-fold
GROUP_COL = "model_group"  # mẫu xe (hãng + dòng xe), dùng cho GroupKFold

BATTERY = "battery_kwh"            # dung lượng pin khả dụng (kWh)
EFFICIENCY = "efficiency_wh_km"    # mức tiêu thụ điện (Wh/km)
TOP_SPEED = "top_speed_kmh"        # tốc độ tối đa (km/h)
ACCEL = "accel_0_100_s"            # thời gian tăng tốc 0–100 km/h (s)
FAST_CHARGE = "fast_charge_kw"     # công suất sạc nhanh DC (kW)
SEATS = "seats"                    # số chỗ
LENGTH = "length_mm"               # chiều dài xe (mm)
DRIVETRAIN = "drivetrain"          # kiểu dẫn động (phân loại)
BODY_TYPE = "car_body_type"        # kiểu thân xe (phân loại)
BRAND = "brand"                    # hãng, đã gộp các hãng ít xe (phân loại)

NUMERIC_FEATURES = [BATTERY, EFFICIENCY, TOP_SPEED, ACCEL, FAST_CHARGE, SEATS, LENGTH]
CATEGORICAL_FEATURES = [DRIVETRAIN, BODY_TYPE, BRAND]

# 8 biến người dùng tự nhập được trong app (M3)
APP_FEATURES = [BATTERY, TOP_SPEED, ACCEL, FAST_CHARGE, SEATS, LENGTH, DRIVETRAIN, BODY_TYPE]
