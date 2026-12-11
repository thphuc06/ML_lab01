# Dự đoán quãng đường xe điện bằng hồi quy tuyến tính

Đồ án Lab 01 (Linear Regression), môn Nhập môn Học máy (CSC14005), Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM. Nhóm 2.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-frontend-61DAFB?logo=react&logoColor=black)
![Dataset](https://img.shields.io/badge/dataset-CC%20BY%204.0-lightgrey)

**[Báo cáo PDF (20 trang)](report/Lab01_Nhom2_report.pdf)** · **[Video demo ứng dụng](submission/demo.mp4)** · **[Đề bài](docs/Lab01_de_bai.pdf)**

## Mục lục

- [Tổng quan](#tổng-quan)
- [Kết quả chính](#kết-quả-chính)
- [Ứng dụng](#ứng-dụng)
- [Phương pháp](#phương-pháp)
- [Chạy nhanh](#chạy-nhanh)
- [Tái lập toàn bộ kết quả](#tái-lập-toàn-bộ-kết-quả)
- [Cấu trúc repo](#cấu-trúc-repo)
- [Nhóm thực hiện](#nhóm-thực-hiện)
- [Dành cho thành viên nhóm](#dành-cho-thành-viên-nhóm)
- [Nguồn tham khảo](#nguồn-tham-khảo)

## Tổng quan

Quãng đường đi được sau một lần sạc là thông số quan trọng khi so sánh xe điện, nhưng nó phụ thuộc đồng thời vào dung lượng pin, kiểu thân xe, kiểu dẫn động và hiệu năng. Đồ án xây dựng và so sánh **năm mô hình hồi quy tuyến tính** dự đoán `range_km` (quãng đường thực tế ước tính, km) từ thông số kỹ thuật, trên bộ dữ liệu **Electric Vehicle Specs 2025** (477 phiên bản thuộc 162 mẫu xe sau làm sạch).

Trọng tâm không chỉ là sai số nhỏ nhất mà là trả lời: mỗi thông số gắn với quãng đường ra sao, các giả định của hồi quy tuyến tính có thỏa không, và hồi quy tuyến tính dùng được đến đâu. Sản phẩm gồm báo cáo, các notebook tái lập được và một ứng dụng web dự đoán quãng đường.

## Kết quả chính

Mọi mô hình được đánh giá trên cùng 5 fold chia theo mẫu xe, nên chỉ số dưới đây là sai số trên **mẫu xe chưa thấy khi huấn luyện** (thang km, trung bình qua 5 fold).

| Mô hình | Biến đầu vào và dạng hàm | Số tham số | R² CV | RMSE CV (km) | MAE CV (km) |
|---|---|---:|---:|---:|---:|
| M1. Hồi quy đơn | Dung lượng pin | 2 | 0,755 | 48,4 | 37,3 |
| M2. Log-log | log(pin), log(mức tiêu thụ điện) | 3 | 0,909 | 29,7 | 23,1 |
| M3. Đa biến (dùng trong app) | 8 thông số người dùng tự nhập được | 15 | 0,893 | 32,1 | 24,8 |
| M4. Có tương tác | M3 + pin × kiểu thân xe + pin × kiểu dẫn động | 23 | 0,901 | 30,6 | 23,3 |
| M5. Ridge (Lasso) | Đủ 7 biến số, kiểu xe và hãng xe, đã chuẩn hóa | 50 | 0,924 (0,921) | 26,3 (27,0) | 19,2 (19,7) |

Những điều rút ra từ kết quả mô hình:

- **Dung lượng pin chi phối mạnh và ổn định:** mỗi kWh gắn với khoảng 4,5 km ở hồi quy đơn và 4,2–4,3 km ở các mô hình bội khi giữ nguyên các thông số khác.
- **Hồi quy đơn không đủ để dự đoán:** thêm kiểu thân xe, kiểu dẫn động và năm thông số kỹ thuật (M3) giảm RMSE từ 48,4 xuống 32,1 km và xóa độ lệch hệ thống theo kiểu thân xe.
- **Mỗi kWh pin không cho thêm số km như nhau ở mọi kiểu xe:** kiểm định F của các số hạng tương tác trong M4 có p ≈ 3·10⁻¹⁶, kết luận giữ nguyên khi dùng sai số chuẩn theo cụm mẫu xe.
- **M5 có sai số nhỏ nhất nhờ dùng thêm mức tiêu thụ điện và hãng xe;** bỏ mức tiêu thụ thì RMSE của M5 tăng lên 29,1 km. Trong các mô hình chỉ dùng 8 thông số của app, M3 và M4 chênh nhau 1,5 km, nhỏ hơn độ dao động giữa các fold.
- **Giả định:** phần dư của các mô hình có phương sai thay đổi và tương quan giữa các phiên bản cùng mẫu xe, nên mọi kiểm định quan trọng được tính lại bằng sai số chuẩn vững (HC3) và theo cụm mẫu xe.

Phân tích đầy đủ ở chương 4 và 5 của [báo cáo](report/Lab01_Nhom2_report.pdf).

## Ứng dụng

**EV Range Lab** là ứng dụng web (FastAPI + React) dùng mô hình M3:

- Nhập 8 thông số kỹ thuật, nhận quãng đường dự đoán kèm **khoảng dự báo 95%**, tự cập nhật khi đổi thông số.
- **Biểu đồ ảnh hưởng:** quét một thông số trong miền dữ liệu, giữ nguyên các thông số còn lại, để thấy dự đoán thay đổi ra sao; đối chiếu với dữ liệu quan sát.
- **Cảnh báo ngoại suy** khi một thông số nằm ngoài miền dữ liệu huấn luyện; hiển thị R², RMSE, MAE đánh giá chéo của mô hình.

![Giao diện EV Range Lab](report/figures/app/overview.png)

Xem [video demo](submission/demo.mp4) và hướng dẫn chạy ở [app/README.md](app/README.md).

## Phương pháp

- **Dữ liệu:** đối chiếu từng cột với trang nguồn ev-database.org, làm sạch (478 → 477 dòng), gộp nhóm hiếm, kiểm tra rò rỉ của cột mức tiêu thụ điện và đa cộng tuyến (VIF). Chi tiết ở [data/README.md](data/README.md).
- **Đánh giá:** 5 fold chia theo mẫu xe (mọi phiên bản của một mẫu xe nằm cùng một fold), dùng chung cho cả năm mô hình; sai số luôn tính trên thang km, kể cả mô hình log.
- **Chẩn đoán giả định:** phần dư theo giá trị dự đoán (LOWESS), Q-Q plot, Durbin–Watson, Breusch–Pagan, Jarque–Bera và VIF cho mọi mô hình; sai số chuẩn HC3 và theo 162 cụm mẫu xe cho các kiểm định.
- **Phụ lục:** huấn luyện M1 bằng gradient descent, Adam và AdamW để đối chiếu với nghiệm OLS dạng đóng.

## Chạy nhanh

Cần Python 3.11 trở lên. Chạy ở thư mục gốc repo:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`requirements.txt` cài package `evrange` (trong `src/`) ở chế độ editable, nên notebook và app import được `from evrange import ...` ngay.

**Chạy ứng dụng** (cần thêm Node.js 20.19+ hoặc 22.12+), mở hai terminal:

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir app/backend
```

```powershell
cd app/frontend
npm ci
npm run build
npm run preview
```

Mở <http://127.0.0.1:4173/>.

**Build báo cáo** (cần MiKTeX hoặc TeX Live với XeLaTeX và BibTeX):

```powershell
.\scripts\build_report.ps1
```

PDF nằm ở `report/build/main.pdf`. Nếu build lỗi do file trung gian cũ, chạy `.\scripts\build_report.ps1 -Clean` rồi build lại.

## Tái lập toàn bộ kết quả

Kết quả, bảng và hình đã có sẵn trong repo. Để tạo lại từ đầu:

1. Chạy các notebook trong `notebooks/` theo thứ tự (Restart & Run All): `01_data_cleaning` → `02_eda` → `M1_simple`, `M2_loglog`, `M3_multiple_app`, `M4_interaction`, `M5_ridge_lasso` → `91_appendix_adam` → `90_comparison`. Notebook 90 tổng hợp kết quả của M1–M5 và tự kiểm tra tính nhất quán (mục 2 phải báo "Không phát hiện vấn đề.").
2. Sinh các bảng gọn và hình chẩn đoán mà báo cáo dùng (khoảng 1 phút):

   ```powershell
   python scripts/make_compact_tables.py
   ```

3. Build báo cáo như trên. Bảng và hình được chèn bằng macro, nên báo cáo luôn dùng số mới nhất.

## Cấu trúc repo

<details>
<summary>Xem cây thư mục</summary>

```
ML_lab01/
├── data/
│   ├── raw/           CSV gốc tải từ Kaggle (không sửa)
│   └── processed/     ev_clean.csv, dữ liệu sạch dùng cho mọi mô hình
├── src/evrange/       code dùng chung: làm sạch dữ liệu, chia fold theo mẫu xe, metric, chẩn đoán, xuất kết quả
├── notebooks/         làm sạch, EDA, M1–M5, so sánh (90), phụ lục Adam (91)
├── results/
│   ├── metrics/       Mx.json: kết quả từng mô hình theo một schema chung
│   ├── cv_predictions/Mx.csv: dự đoán trên dữ liệu chưa thấy (km)
│   └── models/        M3.pkl và M3_meta.json cho ứng dụng
├── app/
│   ├── backend/       FastAPI: nạp M3, trả dự đoán, khoảng dự báo và dữ liệu cho biểu đồ
│   └── frontend/      React (Vite): form nhập, kết quả, biểu đồ
├── report/            báo cáo LaTeX; tables/, figures/ do notebook và script sinh ra; Lab01_Nhom2_report.pdf
├── scripts/           build_report.ps1, make_compact_tables.py
├── submission/        demo.mp4 (video demo)
└── docs/              đề bài, phân công, quy ước, checklist, ghi chú bàn giao
```

</details>

## Nhóm thực hiện

| Thành viên | Vai trò | Mô hình phụ trách |
|---|---|---|
| Trần Hoàng Phúc | Dữ liệu: làm sạch, EDA, pipeline dùng chung | M1: hồi quy đơn |
| Bùi Thị Bích Loan | Phương pháp và kiểm định; phụ lục GD, Adam, AdamW | M2: log-log |
| Lê Nguyễn Quốc Học | Ứng dụng web và video demo | M3: đa biến cho ứng dụng |
| Nguyễn Hữu Gia Minh | So sánh tổng hợp và thảo luận | M4: có tương tác |
| Nguyễn Lê Hoàng Khải | Biên tập báo cáo và đóng gói nộp bài | M5: Ridge và Lasso |

Giảng viên: TS. Bùi Tiến Lên, ThS. Võ Nhật Tân. Phần đóng góp chi tiết ở phụ lục A của báo cáo.

## Dành cho thành viên nhóm

- [Phân công](docs/phan_cong.md) · [Quy ước làm việc](docs/quy_uoc.md) · [Checklist nộp bài](docs/checklist_nop_bai.md)
- Ghi chú bàn giao: [TV1](docs/handoff_TV1.md) · [TV2](docs/handoff_TV2_Loan.md) · [TV4](docs/handoff_TV4.md)
- **Nộp bài:** đại diện nhóm tự tạo file `Group 2.zip` theo mục 4 của đề, gồm báo cáo PDF (bản build từ `main` mới nhất, cũng là `report/Lab01_Nhom2_report.pdf`), video `submission/demo.mp4`, `requirements.txt`, thư mục `data/` và link GitHub của repo này thay cho thư mục mã nguồn; rồi nộp lên Moodle.

## Nguồn tham khảo

- U. Ahir, *Electric Vehicle Specs Dataset (2025)*, Kaggle, phiên bản 1, 06/2025, giấy phép CC BY 4.0: <https://www.kaggle.com/datasets/urvishahir/electric-vehicle-specifications-dataset-2025>
- EV Database, nguồn gốc của dữ liệu: <https://ev-database.org>
- Bùi Tiến Lên, *Phân tích dữ liệu*, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM, 2023.

Danh sách đầy đủ (kiểm định thống kê, thư viện) ở mục Tài liệu tham khảo của báo cáo.
