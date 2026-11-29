# Ứng dụng dự đoán quãng đường xe điện

Chủ: TV3 (Học). Mô tả trong report: chương 6.

```
app/
├── backend/            FastAPI, nạp mô hình từ results/models/, trả dự đoán
│   ├── main.py         các endpoint /api/...
│   └── schemas.py      kiểu dữ liệu vào/ra
└── frontend/           React + Vite + Recharts
    ├── src/App.jsx     bố cục trang, giữ state
    ├── src/api.js      gọi backend
    └── src/components/ form nhập, thẻ kết quả, biểu đồ, cảnh báo, chỉ số mô hình
```

## Luồng tích hợp mô hình

1. `notebooks/M3_multiple_app.ipynb` fit mô hình bằng statsmodels formula API (công thức tự xử lý biến giả,
   nên app dùng lại đúng tiền xử lý), rồi `export.save_model(res, "M3", meta)` lưu vào `results/models/`.
2. Backend nạp mô hình lúc khởi động (`export.load_model`), dùng `get_prediction()` để có khoảng dự báo 95%.
3. Frontend gọi `/api/meta` để dựng form (min/max, mức của biến phân loại), `/api/predict` khi người dùng
   đổi giá trị, `/api/effect` và `/api/data` cho biểu đồ.

## Yêu cầu của đề (mục 3.4) và nơi làm

| Yêu cầu | Component / endpoint |
|---|---|
| Nhập dữ liệu mới, chỉnh giá trị các biến | `PredictForm.jsx` |
| Xem kết quả dự đoán rõ ràng (kèm khoảng dự báo 95%) | `PredictionCard.jsx`, `/api/predict` |
| Biểu đồ ảnh hưởng của biến đầu vào tới dự đoán | `EffectChart.jsx`, `/api/effect` |
| Biểu đồ xu hướng trong dữ liệu | `DataExplorer.jsx`, `/api/data` |
| (Không bắt buộc) R², RMSE của mô hình | `ModelMetrics.jsx`, `/api/meta` |
| Cảnh báo ngoại suy | `ExtrapolationWarning.jsx`, `warnings` trong `/api/predict` |

## Chạy

Cần Python (đã `pip install -r requirements.txt`) và Node.js 20 trở lên. Mở hai terminal ở thư mục gốc repo.

Backend (cổng 8000):

```powershell
uvicorn main:app --reload --port 8000 --app-dir app/backend
```

Frontend (cổng 5173, gọi `/api` qua proxy tới backend):

```powershell
cd app/frontend; npm install; npm run dev
```

Mở <http://localhost:5173>. Ảnh chụp giao diện cho report lưu vào `report/figures/app/`
(ví dụ `overview.png`, `effects.png`).
