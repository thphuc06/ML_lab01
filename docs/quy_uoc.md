# Quy ước làm việc

Đọc hết trước khi bắt đầu code. Mục tiêu: 5 người làm song song mà không đụng file của nhau, và mọi con số trong report đều sinh ra từ code.

## 1. Git

- Nhánh `main` luôn chạy được. Mỗi người làm trên nhánh riêng rồi mở Pull Request vào `main`:
  `tv1-data`, `tv2-method`, `tv3-app`, `tv4-compare`, `tv5-edit` (tạo nhánh con nếu cần, ví dụ `tv1-m1`).
- Trước khi bắt đầu mỗi buổi: `git pull origin main` rồi merge `main` vào nhánh của mình.
- **Chỉ sửa file mình phụ trách** (cột "chủ" ở bảng dưới). Muốn sửa file của người khác thì nhắn người đó hoặc ghi chú trong PR.
- Commit nhỏ, message tiếng Việt hoặc tiếng Anh đều được, nói rõ làm gì: `M1: thêm Q-Q plot`, `ch2: viết mục tiền xử lý`.
- Không commit: `.venv/`, `node_modules/`, file build LaTeX, video, file zip, `kaggle.json` (đã có trong `.gitignore`).
  Ngoại lệ duy nhất: video demo nộp bài `submission/demo.mp4` (TV3 đã commit để video có sẵn khi tạo file nộp).

| File / thư mục | Chủ |
|---|---|
| `src/evrange/config.py`, `data.py`, `cv.py`, `metrics.py`, `export.py` | TV1 |
| `src/evrange/diagnostics.py` | TV2 |
| `notebooks/01_*`, `02_*`, `M1_*` | TV1 |
| `notebooks/M2_*`, `91_*` | TV2 |
| `notebooks/M3_*`, `app/` | TV3 |
| `notebooks/M4_*`, `90_*` | TV4 |
| `notebooks/M5_*`, `scripts/`, `requirements.txt` | TV5 |
| `report/main.tex`, `preamble.tex`, `references.bib`, `appendix/A_*` | TV5 (mọi người được thêm entry vào `.bib`) |
| `report/chapters/...` | theo bảng ở [phan_cong.md](phan_cong.md) mục 3 (kèm bảng chương 4 của bản cuối) |
| `scripts/make_compact_tables.py`, `report/tables/compact_*` | TV5 (sinh tự động, không sửa tay) |
| `report/Lab01_Nhom2_report.pdf` | TV5: bản PDF cuối để xem trên GitHub, chép từ `report/build/main.pdf` mỗi khi report thay đổi |

## 2. Dữ liệu và đánh giá

- Mọi notebook đọc dữ liệu bằng `evrange.data.load_clean()`. **Không** đọc trực tiếp CSV, **không** tự chia train/test.
- Đánh giá chéo bằng `evrange.cv` (5 fold chia theo mẫu xe theo ý tưởng GroupKFold, `SEED` trong `config.py`). Cả nhóm dùng chung một cách chia fold, nên kết quả các mô hình so được với nhau.
- Chỉ số trên dữ liệu chưa thấy (out-of-fold) luôn tính bằng **km**. Mô hình dùng log thì đổi ngược về km trước khi gọi `evrange.metrics`.
- Chỉ số trên train (R², R² hiệu chỉnh, AIC, BIC, bảng hệ số) lấy từ mô hình fit trên toàn bộ dữ liệu sạch.

## 3. Đầu ra của mỗi notebook mô hình

Khi chạy xong notebook `Mx_*.ipynb` phải sinh ra đủ các file sau (dùng các hàm trong `evrange.export`):

| File | Nội dung | Ai dùng |
|---|---|---|
| `results/metrics/Mx.json` | Kết quả theo schema dưới | TV4 (`90_comparison`) |
| `results/cv_predictions/Mx.csv` | Cột `row_id, fold, y_true, y_pred` (km) | TV4 |
| `report/tables/Mx_coef.tex` | Bảng hệ số | `4_x_Mx.tex` |
| `report/tables/Mx_fit.tex` | R², R² hiệu chỉnh, AIC, BIC, và CV R², RMSE, MAE (mean ± std) | `4_x_Mx.tex` |
| `report/figures/Mx/residuals_vs_fitted.pdf` | Phần dư theo giá trị dự đoán | `4_x_Mx.tex` |
| `report/figures/Mx/qq.pdf` | Q-Q plot phần dư | `4_x_Mx.tex` |

Schema của `results/metrics/Mx.json`:

```json
{
  "model": "M1",
  "owner": "TV1",
  "formula": "range_km ~ battery_kwh",
  "target_scale": "km",
  "n_obs": 478,
  "n_params": 2,
  "train": {"r2": 0.0, "adj_r2": 0.0, "aic": 0.0, "bic": 0.0},
  "cv": {
    "r2":   {"mean": 0.0, "std": 0.0, "folds": [0.0, 0.0, 0.0, 0.0, 0.0]},
    "rmse": {"mean": 0.0, "std": 0.0, "folds": [...]},
    "mae":  {"mean": 0.0, "std": 0.0, "folds": [...]}
  },
  "key_coef": {"name": "battery_kwh", "value": 0.0, "ci_low": 0.0, "ci_high": 0.0},
  "diagnostics": {"jarque_bera_p": 0.0, "breusch_pagan_p": 0.0, "max_vif": 0.0},
  "notes": ""
}
```

`target_scale` là `"km"` hoặc `"log"` (thang dùng khi fit; chỉ số CV luôn tính bằng km). `key_coef` là hệ số của dung lượng pin, TV4 dùng để so sánh ở mục 4.4.1 của report. Với mô hình không có khoảng tin cậy (mô hình có phạt như M5), `ci_low` và `ci_high` là `null`.

## 4. Report LaTeX

- Mỗi người chỉ sửa file của mình trong `report/chapters/`. Không sửa `main.tex`, `preamble.tex` (nhờ TV5).
- Bảng và hình do notebook sinh ra thì chèn bằng macro, **không chép số bằng tay**:
  - `\inputtable{M1_coef}` chèn `report/tables/M1_coef.tex`
  - `\modelfig{M1/qq}{Chú thích}{fig:m1-qq}` chèn `report/figures/M1/qq.pdf`
  - `\modelfigfixed{...}` giống `\modelfig` nhưng ghim hình đúng chỗ viết (dùng khi hình dễ bị đẩy sang mục sau).
  Nếu file chưa có, PDF hiện khung "chưa có" thay vì lỗi, nên report luôn build được.
- Chạy lại notebook là bảng và hình trong report tự cập nhật. Các bảng gọn `compact_*` và hình `comparison/diag_grid` mà chương 2, 4 dùng thì sinh lại bằng `python scripts/make_compact_tables.py` (chạy sau các notebook).
- Hình vẽ tay hoặc ảnh chụp app để trong `report/figures/<thư mục của mình>/`.
- Label: `fig:<mô hình hoặc chương>-<tên>`, `tab:...`, `sec:...`, `eq:...`. Ví dụ `fig:m2-qq`, `tab:comparison`.
- Chỗ chưa viết đánh dấu `\todo{...}` (hiện chữ đỏ trong PDF). Trước khi nộp TV5 tìm và xoá hết.
- Tài liệu tham khảo: thêm entry vào `report/references.bib`, trích bằng `\cite{key}`.
- Viết tiếng Việt, dùng **dấu phẩy thập phân** (đã chốt). `export.save_table_tex` tự đổi dấu chấm sang dấu phẩy khi xuất bảng, nên không sửa tay file `.tex` sinh ra. Đơn vị km, kWh, Wh/km.

## 5. Diễn giải

- Chỉ dựa trên kết quả mô hình (hệ số, chỉ số, kiểm định, hình). Không dùng kiến thức chuyên ngành bên ngoài.
- Diễn giải hệ số trong mô hình bội luôn kèm "khi các biến khác giữ nguyên".
- Phân biệt rõ chỉ số trên train và trên dữ liệu chưa thấy (CV).

## 6. Dùng AI

Theo đề, AI chỉ để tham khảo. Nội dung phải tự hiểu, tự kiểm tra và viết lại cho đúng bài toán. Dùng quá mức có thể bị trừ tới 50% điểm.
