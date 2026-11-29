# ML Lab 01: Dự đoán quãng đường xe điện bằng hồi quy tuyến tính

Đồ án Lab 01 (Linear Regression), nhóm **[Group-ID]**, 5 thành viên.

- **Dataset:** [Electric Vehicle Specs 2025](https://www.kaggle.com/datasets/urvishahir/electric-vehicle-specifications-dataset-2025) (Kaggle, nguồn gốc ev-database.org, CC BY 4.0)
- **Biến cần dự đoán:** `range_km`, quãng đường xe đi được sau một lần sạc (km)
- **Phân công chi tiết:** [docs/phan_cong.md](docs/phan_cong.md)
- **Quy ước làm việc:** [docs/quy_uoc.md](docs/quy_uoc.md), **đọc file này trước khi code**
- **Checklist nộp bài:** [docs/checklist_nop_bai.md](docs/checklist_nop_bai.md)
- **Đề bài:** [docs/Lab01_de_bai.pdf](docs/Lab01_de_bai.pdf)

## Ai làm gì

| TV | Tên | Vai trò | Mô hình | Notebook | Report |
|---|---|---|---|---|---|
| TV1 | Phúc | Dữ liệu | M1: `range ~ pin` | `01_data_cleaning`, `02_eda`, `M1_simple` | ch1, ch2, `3_2_M1`, `4_1_M1` |
| TV2 | Loan | Phương pháp, kiểm định | M2: log-log | `M2_loglog`, `91_appendix_adam` | `3_1_method`, `3_3_M2`, `4_2_M2`, phụ lục B |
| TV3 | Học | Ứng dụng | M3: đa biến cho app | `M3_multiple_app` | ch6, `3_4_M3`, `4_3_M3` |
| TV4 | Minh | So sánh tổng hợp | M4: có tương tác | `M4_interaction`, `90_comparison` | `3_5_M4`, `4_4_M4`, `4_6`, `4_7` |
| TV5 | Khải | Biên tập, nộp bài | M5: Ridge, Lasso | `M5_ridge_lasso` | ch5, `3_6_M5`, `4_5_M5`, phụ lục A, bib |

Code dùng chung trong `src/evrange/`: TV1 viết `data.py`, `cv.py`, `metrics.py`, `export.py`; TV2 viết `diagnostics.py`.

## Cấu trúc repo

```
ML_lab01/
├── docs/              đề bài, phân công, quy ước, checklist
├── data/
│   ├── raw/           CSV gốc tải từ Kaggle (không sửa)
│   └── processed/     ev_clean.csv (sinh từ notebooks/01_data_cleaning.ipynb)
├── src/evrange/       code dùng chung: đọc và làm sạch dữ liệu, GroupKFold, metric, chẩn đoán, xuất kết quả
├── notebooks/         EDA, M1–M5, so sánh, phụ lục Adam
├── results/
│   ├── metrics/       Mx.json, kết quả từng mô hình theo một schema chung (TV4 gom)
│   ├── cv_predictions/Mx.csv, dự đoán out-of-fold
│   └── models/        mô hình đã train cho app (+ file meta)
├── app/
│   ├── backend/       FastAPI: nạp mô hình, trả dự đoán và khoảng dự báo
│   └── frontend/      React (Vite): form nhập, kết quả, biểu đồ
├── report/            LaTeX: mỗi chương một file, chương 3 và 4 mỗi mô hình một file
└── scripts/           build report, đóng gói file nộp
```

## Cài đặt

Python 3.11 trở lên. Chạy ở thư mục gốc repo:

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\Activate.ps1
```

```powershell
pip install -r requirements.txt
```

`requirements.txt` có dòng `-e .`, nên package `evrange` được cài ở chế độ editable. Mọi notebook và app import được `from evrange import ...` mà không cần chỉnh `sys.path`. Sửa code trong `src/` thì chỉ cần restart kernel.

Notebook: mở bằng VS Code hoặc `jupyter lab`, chọn kernel `.venv`.

## Thứ tự làm

1. **TV1:** tải dữ liệu vào `data/raw/` (xem [data/README.md](data/README.md)), điền tên cột trong `src/evrange/config.py`, viết `data.py`, `cv.py`, `metrics.py`, `export.py`, chạy `01_data_cleaning` để sinh `data/processed/ev_clean.csv`.
   **TV2:** viết `diagnostics.py`. Trong lúc chờ, cả nhóm đọc giáo trình (mục II, chương 4–8).
2. **Cả nhóm:** mỗi người làm notebook mô hình của mình (đã có khung theo mẫu chung), chạy xong thì kết quả tự ghi vào `results/` và `report/`. Viết tiểu mục của mình ở chương 3 và 4.
3. **TV4:** chạy `90_comparison`, viết 4.6–4.7. **TV3:** làm app với mô hình đã chốt, quay video.
4. **TV5:** ghép report, cả nhóm đọc chéo, TV5 đóng gói và nộp.

## Chạy app

Xem [app/README.md](app/README.md). Tóm tắt: chạy backend bằng `uvicorn` ở cổng 8000, frontend bằng `npm run dev` ở cổng 5173.

## Build report

Cần MiKTeX hoặc TeX Live (XeLaTeX + biber):

```powershell
.\scripts\build_report.ps1
```

File PDF nằm ở `report/build/main.pdf`.

## Nộp bài (TV5)

```powershell
python scripts/make_submission.py
```

Script tạo `submission/Group [Group-ID].zip` theo đúng mục 4 của đề. Nhớ thay `GROUP_ID` trong script trước khi nộp.
