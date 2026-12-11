# Dữ liệu

## Nguồn

- **Dataset:** Electric Vehicle Specs Dataset (2025), tác giả Urvish Ahir, Kaggle:
  <https://www.kaggle.com/datasets/urvishahir/electric-vehicle-specifications-dataset-2025>
- **Phiên bản:** 1, cập nhật 20/06/2025
- **Nguồn gốc:** ev-database.org (mỗi dòng có link `source_url` tới trang của xe)
- **License:** CC BY 4.0 (cho phép phân phối lại nếu ghi nguồn)
- **Kích thước gốc:** 478 dòng × 22 cột. Sau làm sạch: 477 dòng × 19 cột, 162 mẫu xe.

Dữ liệu được commit thẳng vào repo (86 KB) để link không bao giờ chết.

## Thư mục

| File | Nội dung | Ai tạo |
|---|---|---|
| `raw/electric_vehicles_spec_2025.csv` | CSV gốc, **không sửa tay**. Tên gốc trên Kaggle là `electric_vehicles_spec_2025.csv.csv`, đã bỏ đuôi `.csv` thừa | tải từ Kaggle |
| `processed/ev_clean.csv` | Dữ liệu sau làm sạch; mọi notebook đọc file này qua `evrange.data.load_clean()` | `notebooks/01_data_cleaning.ipynb` |

Tải lại bằng Kaggle CLI (cần `kaggle.json` của tài khoản mình, **không commit file này**):

```powershell
kaggle datasets download -d urvishahir/electric-vehicle-specifications-dataset-2025 -p data/raw --unzip
```

## Các cột sau làm sạch

Tên cột chuẩn được khai báo trong `src/evrange/config.py`. Đã đối chiếu với ev-database.org (xem `01_data_cleaning`, mục 5).

| Cột | Đơn vị | Ý nghĩa | Ghi chú |
|---|---|---|---|
| `row_id` | | chỉ số dòng 0..476 | dùng ghép dự đoán out-of-fold |
| `brand` | | hãng | hãng có < 5 xe gộp vào `Other` (32 nhóm) |
| `model` | | tên phiên bản | |
| `model_group` | | mẫu xe = hãng + dòng xe | nhóm để chia 5 fold theo mẫu xe, kiểu GroupKFold (162 nhóm) |
| `range_km` | km | **target**: quãng đường thực tế ước tính (EVDB Real Range, không phải WLTP) | |
| `battery_kwh` | kWh | dung lượng pin **khả dụng** (useable) | mô tả Kaggle ghi "gross" nhưng thực tế là useable |
| `efficiency_wh_km` | Wh/km | mức tiêu thụ điện | **không nhất quán**: đa số là số WLTP, khoảng 4% là mức tiêu thụ thực tế = pin ÷ range |
| `top_speed_kmh` | km/h | tốc độ tối đa | |
| `accel_0_100_s` | s | thời gian tăng tốc 0–100 km/h | |
| `fast_charge_kw` | kW | công suất sạc DC **trung bình 10–80%**, không phải công suất tối đa | |
| `seats` | chỗ | số chỗ | |
| `length_mm`, `width_mm`, `height_mm` | mm | kích thước | |
| `drivetrain` | | AWD, FWD, RWD | |
| `car_body_type` | | kiểu thân xe | Cabriolet + Coupe gộp thành `Coupe/Cabriolet` |
| `torque_nm` | Nm | mô-men xoắn | thiếu 7 |
| `towing_capacity_kg` | kg | khả năng kéo | thiếu 26 |
| `cargo_volume_l` | L | thể tích khoang hành lý | thiếu 4 (3 giá trị gốc đo bằng "Banana Boxes") |

Cột đã bỏ: `battery_type` (hằng số), `fast_charge_port` (gần hằng số), `number_of_cells` (thiếu 42%),
`segment` (gần trùng `car_body_type`), `source_url` (định danh). Dòng đã bỏ: 1 xe thiếu công suất sạc DC.
