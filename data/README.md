# Dữ liệu

## Nguồn

- **Dataset:** Electric Vehicle Specs 2025, Kaggle: <https://www.kaggle.com/datasets/urvishahir/electric-vehicle-specifications-dataset-2025>
- **Nguồn gốc:** ev-database.org, <https://ev-database.org>
- **License:** CC BY 4.0 (cho phép phân phối lại nếu ghi nguồn), TODO(TV1): kiểm tra lại trên trang Kaggle
- **Ngày cập nhật trên Kaggle:** TODO(TV1)
- **Kích thước:** 478 dòng × 22 cột (theo báo cáo chọn dataset), TODO(TV1): xác nhận sau khi tải

Dữ liệu được commit thẳng vào repo (file nhỏ) để link không bao giờ chết. Nếu cần link dự phòng trên Google Drive, TV1 ghi vào đây: TODO.

## Tải dữ liệu

Cách 1, tải tay: vào trang Kaggle, bấm Download, giải nén file CSV vào `data/raw/`.

Cách 2, Kaggle CLI (cần `kaggle.json` của tài khoản mình, **không commit file này**):

```powershell
kaggle datasets download -d urvishahir/electric-vehicle-specifications-dataset-2025 -p data/raw --unzip
```

Sau khi tải, sửa `RAW_FILE` trong `src/evrange/config.py` cho đúng tên file.

## Thư mục

| Thư mục | Nội dung | Ai tạo |
|---|---|---|
| `raw/` | CSV gốc, **không sửa tay** | TV1 tải về |
| `processed/ev_clean.csv` | Dữ liệu sau làm sạch, mọi notebook đọc file này qua `evrange.data.load_clean()` | sinh từ `notebooks/01_data_cleaning.ipynb` |

## Mô tả cột

TODO(TV1): điền sau khi tải. Bảng này dùng lại cho chương 2 của report.

| Cột | Kiểu | Đơn vị | Ý nghĩa | Dùng làm |
|---|---|---|---|---|
| `range_km` | số | km | Quãng đường sau một lần sạc (ước tính của ev-database) | target |
| … | | | | |
