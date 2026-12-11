# EV Range Lab

Ứng dụng tiếng Việt của nhóm ML_lab01 để dự đoán quãng đường xe điện và khám phá dữ liệu EV Specs 2025. Trang web dùng mô hình M3 và mở thẳng vào form thông số xe. Giao diện gọi chung là "Hồi quy tuyến tính đa biến"; mô hình bên dưới vẫn là M3 (8 thông số, xem chương 6 của report). Video demo: `submission/demo.mp4`.

## Chạy và kiểm tra

Cần Python với `pip install -r requirements.txt` và Node.js 20.19+ (dòng 20) hoặc 22.12 trở lên. Mở hai terminal ở thư mục gốc repo.

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir app/backend
```

```powershell
cd app/frontend
npm ci
npm run build
npm run preview
```

Mở <http://127.0.0.1:4173/>. Khi chỉnh frontend, có thể dùng `npm run dev` tại <http://localhost:5173/>. Giữ backend chạy trong cả hai trường hợp.

- `GET /api/health` báo trạng thái nạp M3. Nếu `model_loaded` là `false`, chạy notebook `notebooks/M3_multiple_app.ipynb` để xuất mô hình và metadata rồi khởi động lại backend.
- `/api/meta`, `/api/predict`, `/api/effect` và `/api/data` phục vụ form, dự đoán và biểu đồ M3 trên web. `/api/data` đọc `data/processed/ev_clean.csv` qua `evrange.data.load_clean()`.
- Mở app với thông số mặc định cho khoảng 380 km, khoảng dự báo 321–439 km. Thử 90 kWh, rồi 170 kWh để thấy dự đoán thay đổi và cảnh báo ngoại suy.
