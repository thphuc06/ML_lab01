# Handoff từ TV1 (Phúc): dữ liệu và pipeline đã sẵn sàng

Chào cả nhóm, phần dữ liệu và code dùng chung đã có trên nhánh `main`. Mọi người bắt đầu làm mô hình của mình được rồi.
Đọc phần **Chung** trước, sau đó đọc phần **gửi riêng** có tên mình.

Repo: <https://github.com/thphuc06/ML_lab01>

> **Cập nhật 11/12/2026 (trạng thái cuối):** mọi việc trong file này đã xong; nội dung bên dưới giữ nguyên để tra cứu.
> Report bản cuối 20 trang; chương 4 đã tái cấu trúc (M1 và M2 gộp ở mục 4.3.1, so sánh ở 4.1, thảo luận ở 4.4), nên
> các số mục 4.1, 4.7 và số trang 35 nhắc bên dưới là của bản cũ. Entry giáo trình `builen_ptdl` đã điền đủ (năm 2023).
> Cách tái lập kết quả và build report: xem [README](../README.md).

---

## Chung (cả nhóm đọc)

### 1. Cài đặt (làm một lần)

Ở thư mục gốc repo:

```powershell
git pull origin main
```

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\Activate.ps1
```

```powershell
pip install -r requirements.txt
```

Mở notebook bằng VS Code hoặc `jupyter lab`, rồi chọn kernel `.venv`. Package `evrange` đã được cài kiểu editable,
nên notebook nào cũng `from evrange import ...` được, không cần chỉnh `sys.path`.

### 2. Đã có gì

| Thành phần | Trạng thái |
|---|---|
| `data/raw/electric_vehicles_spec_2025.csv` | file gốc từ Kaggle, 478 dòng × 22 cột |
| `data/processed/ev_clean.csv` | dữ liệu sạch: **477 dòng × 19 cột, 162 mẫu xe** |
| `evrange.data`, `cv`, `metrics`, `export` | đã viết xong, chạy được |
| `evrange.diagnostics` | đã viết (TV2, PR #3, đã merge 04/12) |
| `notebooks/01_data_cleaning`, `02_eda`, `M1_simple` | đã chạy, output lưu sẵn trong notebook; M1 chạy đủ cả phần chẩn đoán |
| `results/metrics/M1.json`, bảng `M1_*.tex`, hình `figures/M1/` | đã có (cập nhật 04/12) |
| Report chương 1, chương 2, mục 3.2 và 4.1 (M1) | đã viết, không còn `\todo` |

### 3. Cách dùng trong notebook mô hình

Notebook của mỗi người đã có khung theo mẫu chung. Phần cốt lõi như sau:

```python
import statsmodels.formula.api as smf
from evrange import config, data, cv, metrics, diagnostics, export

df = data.load_clean()                      # KHÔNG đọc CSV trực tiếp, KHÔNG tự chia train/test

FORMULA = f"{config.TARGET} ~ {config.BATTERY} + C({config.BODY_TYPE})"

def fit(train_df):
    return smf.ols(FORMULA, data=train_df).fit()

def predict(model, test_df):
    return model.predict(test_df).to_numpy()   # phải trả về KM (mô hình log thì đổi về km ở đây)

cv_result = cv.cross_validate(df, fit, predict)  # GroupKFold 5 fold theo mẫu xe, seed 42
cv_result.fold_metrics       # R², MSE, RMSE, MAE của từng fold
cv_result.summary_frame()    # mean ± std
export.save_oof("M3", cv_result)
```

- **Tên cột:** luôn dùng hằng số trong `config`, không gõ tay. Cụ thể:
  `config.TARGET`, `BATTERY`, `EFFICIENCY`, `TOP_SPEED`, `ACCEL`, `FAST_CHARGE`, `SEATS`, `LENGTH`, `DRIVETRAIN`, `BODY_TYPE`, `BRAND`.
  Danh sách nhóm biến: `config.NUMERIC_FEATURES`, `CATEGORICAL_FEATURES`, `EXTRA_NUMERIC_FEATURES`, `APP_FEATURES`.
  Nhãn tiếng Việt cho hình: `config.label(col)`, ví dụ `"Dung lượng pin (kWh)"`.
- **Biến phân loại** trong công thức statsmodels viết là `C(...)`.
- **Hàm lưu kết quả:**
  - `export.save_table_tex(df, "M3_coef", precision=3, formatters={"p_value": "{:.2g}"}, index=True, column_format=None)`:
    chỉ ghi phần tabular, tự escape `_`.
  - `export.save_figure(fig, "M3", "qq")`: ghi ra `report/figures/M3/qq.pdf` và `.png`.
  - `export.save_metrics(...)`: ghi `results/metrics/M3.json` theo schema trong `docs/quy_uoc.md`.
- **Xem mẫu đã chạy:** notebook `M1_simple.ipynb`. Các ô có tag `needs-tv2` là những ô cần `diagnostics.py`.

### 4. Những điều về dữ liệu cần biết khi diễn giải

Mình đã đối chiếu từng xe với trang ev-database.org (bảng 2.2 trong report):

- `range_km` là **quãng đường thực tế ước tính** (EVDB Real Range), **không phải WLTP**. Ví dụ ID.3 Pro S: 465 km, trong khi WLTP là 558 km.
- `battery_kwh` là dung lượng **khả dụng** (useable), dù mô tả trên Kaggle ghi là "gross".
- `fast_charge_kw` là công suất sạc DC **trung bình 10–80%**, không phải công suất tối đa.
- `efficiency_wh_km` **không nhất quán**: khoảng 86% số xe là mức tiêu thụ theo WLTP, khoảng 4% là mức tiêu thụ thực tế, tức đúng bằng pin ÷ range.
  Không có rò rỉ toàn bộ, nhưng cần nhắc khi diễn giải (xem mục 2.6 của report).
- `efficiency` gần như **không tương quan tuyến tính** với range (r = 0,02). Pin tương quan mạnh nhất (r = 0,88).
- Kiểu thân xe: Cabriolet và Coupe đã gộp thành `Coupe/Cabriolet` (7 xe). Hãng có dưới 5 xe đã gộp vào `Other`, còn 32 nhóm.
- Cột phụ `torque_nm` (thiếu 7), `towing_capacity_kg` (thiếu 26), `cargo_volume_l` (thiếu 4) **còn giá trị thiếu**.
  Ai dùng thì tự xử lý.
- VIF của 7 biến số chính đều dưới 10, lớn nhất là tốc độ tối đa (5,3). Đa cộng tuyến ở mức vừa phải.

### 5. Kết quả M1 để mọi người so sánh

`range ~ pin`: R² train 0,774; R² CV **0,755 ± 0,103**; RMSE CV **48,4 ± 9,5 km**; MAE CV 37,3 km.
Hệ số pin **4,475 km/kWh** (KTC 95% [4,26; 4,69]), ổn định qua 5 fold (từ 4,42 đến 4,53).

Phần dư lệch có hệ thống theo kiểu thân xe: van bị dự đoán cao hơn thực tế khoảng 85 km, sedan và liftback bị dự đoán
thấp hơn khoảng 45 km. Đây là lý do để thêm kiểu thân xe (M3) và tương tác pin × kiểu xe (M4).

### 6. Quy ước (nhắc lại)

- Mỗi người làm trên nhánh riêng (`tv2-method`, `tv3-app`, …) rồi mở Pull Request vào `main`. **Chỉ sửa file mình phụ trách**,
  danh sách ở `docs/quy_uoc.md`.
- Số liệu trong report lấy từ bảng và hình do notebook sinh ra (`\inputtable{...}`, `\modelfig{...}`, `\residpair{M3}`),
  **không chép số bằng tay** vào bảng.
- Diễn giải chỉ dựa trên kết quả mô hình, không thêm kiến thức bên ngoài.
- Tài liệu nào đã dùng thì thêm vào `report/references.bib`.

---

## Gửi riêng Loan (TV2): Phương pháp và kiểm định

1. **`diagnostics.py` là việc cả nhóm đang chờ nhất.** M1 đã chạy xong mọi phần khác, chỉ còn chờ các hàm này.
   Notebook M1 gọi đúng các hàm sau, nên giữ nguyên tên và kiểu trả về:
   - `coef_table(res)`: DataFrame index là tên biến, cột `coef, std_err, t, p_value, ci_low, ci_high`.
   - `fit_stats(res)`: dict có các khoá `r2, adj_r2, aic, bic, n_obs, n_params`.
   - `plot_residuals_vs_fitted(fitted, resid, title)` và `plot_qq(resid, standardize=True, title)`: trả về `matplotlib.figure.Figure`.
   - `vif_table(X)`, `jarque_bera(resid)`, `breusch_pagan(resid, exog)`.
   - `diagnose(res)`: dict có các khoá `jarque_bera_p, breusch_pagan_p, max_vif`.

   Có thể tham khảo cách tính VIF bằng `statsmodels` trong `notebooks/02_eda.ipynb`, mục 7.
2. **M2 dùng `log(efficiency)`:** lưu ý khoảng 4% số xe có efficiency = pin ÷ range. Với nhóm xe này, log(range) =
   log(pin) − log(efficiency) + hằng số đúng tuyệt đối, nên hệ số có thể bị kéo về 1 và −1.
   Nên thử fit lại khi bỏ nhóm xe có tỉ số `pin*1000/(efficiency*range)` trong khoảng 1 ± 2% để xem kết quả có đổi không.
3. `metrics.log_to_km(y_pred_log, train_resid_log=None)` đã có sẵn. Truyền phần dư log trên train vào nếu muốn dùng
   hệ số smearing; nhớ ghi lý do trong mục 3.1 hoặc mục M2.
4. Mục 3.1 có thể tham chiếu cách chia dữ liệu bằng `\ref{sec:data-split}` (đã viết ở mục 2.7).

## Gửi riêng Học (TV3): Ứng dụng

1. M3 dùng `config.APP_FEATURES` (8 biến). Notebook `M3_multiple_app.ipynb` đã dựng sẵn công thức từ danh sách này.
2. `export.save_model(res, "M3", meta)` và `export.load_model("M3")` **đã chạy được**. Backend nạp mô hình lúc khởi động,
   nên chỉ cần notebook M3 lưu mô hình là `/api/health` báo `model_loaded: true`.
3. Gợi ý nội dung `meta` (dùng cho form và cảnh báo ngoại suy): min, max, trung vị của từng biến số; danh sách mức của
   `drivetrain` và `car_body_type` (gồm `Coupe/Cabriolet`); công thức; kết quả CV.
4. Trên giao diện, ghi rõ "công suất sạc DC trung bình 10–80%", không ghi "công suất tối đa", và "quãng đường thực tế
   ước tính", không ghi "WLTP".
5. Khoảng dự báo 95%: dùng `res.get_prediction(df_moi).summary_frame(alpha=0.05)`, lấy các cột `obs_ci_lower` và
   `obs_ci_upper` (khoảng cho một xe mới, không phải `mean_ci`). Ví dụ có trong hình `scatter_fit` của notebook M1.

## Gửi riêng Minh (TV4): So sánh tổng hợp

1. `export.load_all_metrics()` **đã chạy được**: đọc mọi file `results/metrics/*.json` thành một bảng với cột phẳng, ví dụ
   `train.r2`, `cv.rmse.mean`, `key_coef.value`. `M1.json` sẽ có sau khi TV2 xong `diagnostics.py`.
2. `results/cv_predictions/M1.csv` **đã có**, gồm các cột `row_id, fold, y_true, y_pred` (km). Dùng được ngay cho biểu đồ
   dự đoán so với thực tế.
3. Lý do cho M4 có sẵn từ M1: phần dư của M1 khác nhau rõ theo kiểu thân xe (bảng `M1_resid_body`). Nếu tương tác pin ×
   kiểu thân xe có ý nghĩa thì độ dốc của pin sẽ khác nhau giữa các nhóm.
4. Ý cho mục 4.7: R² CV của M1 dao động từ 0,58 đến 0,84 giữa các fold. Fold kém nhất là fold có nhiều van nhất (15%).
   Nên xem các mô hình sau có làm R² đều hơn giữa các fold không.

## Gửi riêng Khải (TV5): Biên tập và nộp bài

1. **M5 (Ridge, Lasso):**
   - Nếu dùng `EXTRA_NUMERIC_FEATURES` thì phải xử lý giá trị thiếu, ví dụ thêm `SimpleImputer` vào pipeline của scikit-learn.
   - `brand` có 32 mức (gồm `Other`); `OneHotEncoder(handle_unknown="ignore")` đã có trong khung.
   - CV bên trong để chọn λ nên chia theo nhóm, ví dụ `GroupKFold` với `groups=train_df[config.GROUP_COL]`. Như vậy
     cách chọn λ nhất quán với cách đánh giá chéo của cả nhóm.
2. **Mình đã sửa `preamble.tex`** (file của bạn), mong bạn xem lại:
   - Thêm `adjustbox` và macro `\inputtablefit{...}` để tự thu nhỏ bảng quá rộng.
   - Thêm `xurl` để URL dài trong tài liệu tham khảo tự xuống dòng.
   - Thêm `\emergencystretch` để giảm tràn lề.
3. **`references.bib`:** đã điền đúng thông tin dataset Kaggle (tác giả Urvish Ahir, phiên bản 1, cập nhật 20/06/2025)
   và ev-database. Entry giáo trình `builen_ptdl` vẫn còn TODO.
4. **Cần chốt dấu thập phân:** đoạn văn ở chương 2 và mục 4.1 dùng dấu phẩy (0,774), còn bảng do code sinh ra dùng dấu
   chấm (0.774). Bạn chọn một kiểu cho cả report rồi báo nhóm.
5. Report hiện build được 35 trang, nhiều trang trong đó là khung trống. Khi mọi người viết xong cần rút gọn để vừa 10–20 trang.

---

## TV1 còn làm gì tiếp

- ~~Hoàn tất M1 khi có `diagnostics.py`~~: xong ngày 04/12 (nhánh `tv1-m1`). Mục 4.1 có thêm sai số chuẩn vững
  (HC3, cluster theo mẫu xe) như M2, và phân tích phần dư theo mức pin.
- ~~Mời mọi người vào repo; chuyển repo sang public~~: xong.
- Hỗ trợ mọi người khi gặp lỗi pipeline: nhắn mình kèm tên notebook, tên ô và thông báo lỗi.
- Đọc chéo phần của một bạn khác trước khi TV5 ghép report.

**Cập nhật 04/12 cho Minh (TV4):** `results/metrics/M1.json` đã có. Chạy lại `90_comparison.ipynb` để bảng so sánh có
đủ R² train, AIC, BIC của M1 và M4 (lúc làm PR #1 chưa có `diagnostics.py` nên hai cột này còn trống).
