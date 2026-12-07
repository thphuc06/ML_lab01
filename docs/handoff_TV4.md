# Handoff từ TV4 (Minh): M4 và phần so sánh tổng hợp

Chào cả nhóm, phần của mình nằm trên nhánh `tv4-compare` (PR vào `main`). Mình cần mọi người lưu kết quả theo đúng
một số điểm dưới đây, để notebook so sánh `90_comparison` gom được cả 5 mô hình.
Đọc phần **Chung** trước, sau đó đọc phần **gửi riêng** có tên mình.

---

## Chung (cả nhóm đọc)

### 1. Đã có gì

| Thành phần | Trạng thái |
|---|---|
| `notebooks/M4_interaction.ipynb` | **Hoàn tất (06/12)**: chạy hết từ đầu với `diagnostics.py`, không còn ô `needs-tv2`. Có thêm kiểm định chênh lệch độ dốc (mục 4.2.1) và chẩn đoán phần dư theo giáo trình mục 8.3 (mục 5.3–5.5) |
| `notebooks/90_comparison.ipynb` | **Đã chạy với M1, M2, M4, M5 (06/12)**. Tự thêm M3 khi có `M3.csv`, `M3.json` |
| `results/metrics/M4.json`, `results/cv_predictions/M4.csv` | Kết quả M4 theo schema chung |
| `report/tables/M4_coef.tex`, `M4_fit.tex`, `M4_interaction_test.tex`, `M4_slopes.tex` | Bảng hệ số, độ khớp, kiểm định tương tác, độ dốc của pin theo nhóm (KTC thường và theo cụm) |
| `report/figures/M4/residuals_vs_fitted`, `qq`, `slopes` | Hình phần dư, Q-Q plot, độ dốc của pin theo nhóm |
| `report/tables/comparison*.tex`; `report/figures/comparison/cv_metrics`, `pred_vs_true`, `battery_coef` | Bảng và hình so sánh (hiện có M1, M2, M4, M5) |
| Report mục 3.5 | Đã viết xong |
| Report mục 4.4 | **Đã viết xong (06/12)**, không còn `\todo` |
| Report mục 4.6, 4.7 | **Đã viết với M1, M2, M4, M5 (06/12)**; còn 5 `\todo` chỉ chờ M3 (TV3) và chốt mô hình cho app |

### 2. Notebook so sánh đọc kết quả của mọi người như thế nào

`90_comparison` **không fit lại** mô hình nào, chỉ đọc hai loại file mà notebook của mỗi người ghi ra
(docs/quy_uoc.md mục 3):

| File | Dùng cho | Nếu thiếu |
|---|---|---|
| `results/cv_predictions/Mx.csv` (`export.save_oof`) | R², RMSE, MAE trên dữ liệu chưa thấy (tính lại theo từng fold), hình dự đoán, sai số theo kiểu thân xe | Mô hình không có trong bảng và hình |
| `results/metrics/Mx.json` (`export.save_metrics`) | R² train, R² hiệu chỉnh, AIC, BIC, `key_coef` (hình hệ số của pin) | Các cột train để trống, không có điểm trên hình hệ số pin |

Mục 2 của notebook tự kiểm tra từng mô hình: đủ 477 dòng, cột `fold` trùng `cv.fold_ids()`, `y_true` khớp `range_km`,
chỉ số CV trong `.json` khớp với `.csv`, có `key_coef`. **Sau khi chạy notebook của mình, mọi người mở `90_comparison`,
chạy lại và xem mục 2 có báo "Không phát hiện vấn đề." không.** Nếu báo lỗi ở mô hình của mình thì sửa trước khi PR.

### 3. Quy ước cho `key_coef` (quan trọng)

Hình "hệ số của pin qua các mô hình" ở mục 4.7 cần mọi hệ số cùng đơn vị **km/kWh**:

| Mô hình | Lưu gì vào `key_coef` |
|---|---|
| M1, M3 (thang km) | Hệ số của `battery_kwh` và khoảng tin cậy 95%, như M1 đang làm |
| M2 (thang log) | **Độ co giãn**: hệ số của `np.log(battery_kwh)` và khoảng tin cậy. Để `target_scale="log"`; notebook 90 tự đổi sang km/kWh |
| M4 (tương tác) | Độ dốc trung bình của pin (đã làm, xem notebook M4 mục 4.2) |
| M5 (Ridge/Lasso) | Hệ số theo **đơn vị gốc** km/kWh, không phải hệ số trên biến đã chuẩn hóa (xem phần gửi Khải). `ci_low`, `ci_high` để `None` |

### 4. Kết quả M4 để mọi người tham khảo

- **Công thức:** đúng như phân công, M3 + pin × kiểu thân xe + pin × kiểu dẫn động. Pin đã trừ trung bình, nhóm tham
  chiếu SUV và AWD; đây chỉ là cách đặt hệ số, giá trị dự đoán y hệt công thức viết trực tiếp (notebook M4 mục 5.2).
- **Độ khớp:** R² train 0,935; R² CV **0,901 ± 0,037**; RMSE CV **30,6 ± 4,7 km**; MAE CV 23,3 km.
- **Câu trả lời:** mỗi kWh pin **không** cho thêm số km như nhau ở mọi kiểu xe. F-test so với M3 cho p ≈ 3·10⁻¹⁶, giữ
  nguyên khi dùng sai số chuẩn HC3 hoặc theo cụm mẫu xe. Độ dốc (tính cho xe AWD): van 2,19 km/kWh, SUV 3,32, hatchback
  4,64; trung bình trên toàn bộ dữ liệu 4,29 km/kWh.
- **Số hạng bậc hai của pin** (phân công cho phép thêm): đã thử, có ý nghĩa trên train nhưng không làm giảm RMSE CV
  (30,7 so với 30,6 km), nên M4 không giữ.
- **Chênh lệch độ dốc theo cặp** (notebook M4 mục 4.2.1): van − SUV, hatchback − SUV, Station/Estate − SUV, FWD/RWD − AWD
  và hatchback − van có ý nghĩa ở cả ba cách tính sai số chuẩn; Sedan − SUV chỉ có ý nghĩa với SE thường và HC3 (p theo
  cụm 0,052); Liftback − SUV không có ý nghĩa.
- **Chẩn đoán** (mục 5): LOWESS gần nằm ngang (không còn lệch theo nhóm như M1); phần dư hình phễu, độ lệch chuẩn từ
  14 km lên 37 km theo giá trị dự đoán, Breusch–Pagan p = 0,0018; Jarque–Bera bác bỏ tính chuẩn (kurtosis 6,6, chủ yếu
  do Mercedes G 580, z = −6,4); Durbin–Watson 0,98 theo thứ tự gốc nhưng 1,99 khi xáo dòng (tương quan giữa các phiên
  bản cùng mẫu xe); VIF lớn nhất 9,9.

### 5. Các phát hiện khi so sánh 4 mô hình (notebook 90, chưa có M3)

- RMSE CV: M5 26,3 km < M2 29,7 < M4 30,6 < M1 48,4. Theo cặp trên cùng 5 fold, M2 và M5 tốt hơn M4 ở 4/5 fold; M4 tốt
  hơn M1 ở cả 5 fold.
- **M2 và M5 dùng mức tiêu thụ điện**, một biến người dùng ứng dụng không tự nhập; trong các mô hình dùng được cho ứng
  dụng, M4 có lỗi nhỏ nhất (mục 3.1 và 8 của notebook 90).
- **Không có dấu hiệu lợi thế của M2, M5 đến từ rò rỉ** (mục 6.1): trên 20 xe có mức tiêu thụ suy ra từ range, M2 và
  M5 sai *nhiều hơn* trên các xe còn lại (dự đoán thấp hơn thực tế trung bình 41 km và 15 km), còn M4 sai như nhau.
- Khoảng chênh RMSE CV − RMSE train tăng theo số tham số: M1 −0,6 km (2 tham số), M4 4,2 km (23), M5 6,4 km (50).

### 6. Hai lưu ý khi viết công thức statsmodels

- **Không đặt biến nào tên `C`** (ví dụ `import ... as C`): công thức dùng hàm `C(...)` nên sẽ báo lỗi
  `'module' object is not callable`.
- **Nhóm tham chiếu mặc định** của `C(car_body_type)` là nhóm đầu tiên theo bảng chữ cái, tức Coupe/Cabriolet, chỉ có
  7 xe. Hệ số các biến giả khi đó là chênh lệch so với 7 xe này, khó diễn giải. Có thể đổi bằng
  `C(car_body_type, Treatment('SUV'))` (SUV có 244 xe); cách này không đổi giá trị dự đoán.

---

## Gửi riêng Phúc (TV1)

1. ~~Khi có `diagnostics.py`, chạy lại M1 để có `results/metrics/M1.json`~~: xong (PR #4); notebook 90 đã có đủ cột
   train và hệ số pin của M1.
2. (Còn mở) Comment ở `src/evrange/config.py` dòng 45 ghi "công suất sạc nhanh DC **tối đa**", trong khi bạn đã kiểm chứng đây
   là công suất **trung bình 10–80%**. Chỉ là comment, không ảnh hưởng kết quả, nhưng nên sửa cho thống nhất.
3. Mục 4.7 của mình có trích bảng `M1_resid_body` và Durbin–Watson của M1 (0,66), lấy từ output notebook M1.
4. Các gợi ý trong phần gửi Minh của `handoff_TV1.md` mình đã dùng hết: `M1.csv` cho hình so sánh, `M1_resid_body`
   làm lý do thiết kế M4 (mục 3.5), và độ dao động R² giữa các fold (mục 4.6: fold kém nhất của M1 và M4 đều là fold
   nhiều van nhất). Notebook 90 đọc thẳng các file `.json` thay vì gọi `export.load_all_metrics()`, để vẫn chạy được
   khi mới chỉ có file `.csv`.

## Gửi riêng Loan (TV2)

1. ~~`diagnostics.py` đang chặn cả M1 lẫn M4~~: xong (PR #3). Notebook M4 chạy hết với các hàm của bạn; M4 cũng dùng
   `vif_table` thay cho hàm VIF riêng (kết quả trùng).
2. ~~Đối chiếu p-value Breusch–Pagan~~: `diagnose()` cho p = 0,0018, khớp con số ≈ 0,002 ở mục 4.4.
3. ~~`key_coef` của M2~~: đúng quy ước; notebook 90 đã đổi độ co giãn sang km/kWh (≈ 5,50 km/kWh tại giá trị trung bình,
   cao hơn rõ M1 4,48, M4 4,29, M5 4,20). Đây chỉ là quy đổi xấp xỉ tại một điểm; nếu bạn có cách giải thích chênh lệch
   này trong mục 4.2 thì báo mình để mục 4.7 viết thống nhất. Mục 6.1 của notebook 90 bổ sung cho
   phân tích độ nhạy của bạn: trên 20 xe có tỉ số trong [0,98; 1,02], M2 dự đoán thấp hơn thực tế trung bình 41 km.
4. Mục 4.7 có nhắc giả định Gauss–Markov và hệ quả khi sai số tương quan, có trích giáo trình (tr. 139, 143). Mục 3.1
   của bạn nên nêu giả định theo cùng cách đánh số để report nhất quán.

## Gửi riêng Học (TV3)

1. **M4 dựng lại công thức M3** từ `config.APP_FEATURES`, giống notebook M3 hiện tại, để làm F-test và so sánh. Mục 4.4
   đang trích số của M3 tính theo công thức đó: R² hiệu chỉnh 0,918, AIC 4600,8, BIC 4663,3, RMSE CV 32,1 km, MAE CV
   24,8 km, hệ số pin 4,21. **Nếu bạn đổi biến của M3, báo mình** để sửa M4 và mục 4.4. Notebook M4 (ô cuối mục 3) tự
   đối chiếu với `results/metrics/M3.json` khi file này có và báo "KHÔNG KHỚP" nếu khác.
2. **Chọn mô hình cho app (mục 4.7):** app nhận 8 biến người dùng tự nhập, nên chỉ M1, M3, M4 dùng trực tiếp được (M2
   cần mức tiêu thụ, M5 cần thêm hãng). M4 có RMSE CV thấp hơn M3 khoảng 1,5 km nhưng dùng 23 tham số so với 15. Mình
   hẹn bạn chốt sau khi có kết quả chính thức của M3.
3. Nếu chọn M4: lưu bằng `export.save_model(res, "M4", meta)` như M3 và đổi `MODEL_NAME` trong backend. Mình đã thử
   lưu bằng joblib, nạp lại và gọi `get_prediction()` cho xe mới: kết quả và khoảng dự báo giống hệt trước khi lưu
   (`center()` tự nhớ trung bình của pin lúc fit).
4. **Lưu ý cho khoảng dự báo trong app** (M3 cũng nên kiểm tra): phần dư của M4 có phương sai thay đổi (độ lệch chuẩn
   14 km ở xe dự đoán thấp, 37 km ở xe dự đoán cao; notebook M4 mục 5.3). `get_prediction()` dùng một phương sai chung,
   nên khoảng dự báo 95% sẽ hơi rộng với xe nhỏ và hơi hẹp với xe pin lớn; nên ghi một câu trong chương 6.
5. Sau khi bạn chạy M3: mình chạy lại `90_comparison`, M3 tự vào bảng và hình (màu các mô hình cũ giữ nguyên).

## Gửi riêng Khải (TV5)

1. **`key_coef` của M5:** pipeline dùng `StandardScaler`, nên hệ số học được là theo pin đã chuẩn hóa. Đổi về km/kWh:
   `coef_chuan_hoa / df["battery_kwh"].std(ddof=0)` (`StandardScaler` dùng độ lệch chuẩn tổng thể). `ci_low`,
   `ci_high` để `None`.
2. **Dict `train` truyền vào `export.save_metrics`** phải có `n_obs` (477) và `n_params` (số hệ số của mô hình), vì
   hàm lấy hai trường này từ `train` để ghi vào `.json`; thiếu thì notebook 90 báo `n_obs` sai. `r2` là R² trên toàn
   bộ dữ liệu; `aic`, `bic` để `None` như khung notebook M5.
3. Mình đã **thêm 2 entry vào `references.bib`**: `mackinnon1985hc` (sai số chuẩn HC3) và `cameron2015cluster` (sai số
   chuẩn theo cụm), dùng ở mục 3.5 và 4.4.
4. `4_6_comparison.tex` dùng `\inputtablefit{comparison}` vì bảng so sánh có 11 cột.
5. **Độ dài:** mục 3.5 khoảng 1 trang, mục 4.4 khoảng 2,5 trang tính cả bảng và hình (khung giấy chờ file chiếm
   nhiều chỗ). Nếu cần rút report về 10–20 trang, có thể bỏ hình `M4/slopes` (số đã có trong đoạn văn) hoặc
   in nhỏ bảng hệ số M4; nhắn mình trước khi cắt.
6. Đoạn văn của mình dùng dấu phẩy thập phân giống chương 2 và mục 4.1; bảng do code sinh ra vẫn dùng dấu chấm. Khi bạn
   chốt một kiểu cho cả report, mình sẽ sửa theo. Bảng `M4_fit` nay cùng định dạng với `M1_fit` (RMSE, MAE 1 chữ số).
7. Kết quả M5 khớp khi đọc từ notebook 90: RMSE train suy từ R² train là 19,9 km, đúng con số 19,88 km ở mục 4.5. Mục
   6.1 của notebook 90 cho số liệu cho câu "mức tiêu thụ có sẵn độc lập hay không" ở mục 4.5: trên 20 xe có mức tiêu
   thụ suy ra từ range, M5 dự đoán thấp hơn thực tế trung bình 15 km (không hưởng lợi từ nhóm xe này).
8. Report hiện build được 47 trang, không có bảng tràn lề.

---

## TV4 còn làm gì tiếp

- ~~Khi có `diagnostics.py`: chạy lại notebook M4, viết nhận xét phần dư và Q-Q ở mục 4.4~~: xong 06/12.
- ~~Khi có kết quả M2, M5: chạy lại `90_comparison`, viết phần M2, M5 ở mục 4.6, 4.7~~: xong 06/12.
- Khi có kết quả M3: chạy lại notebook M4 (kiểm tra số M3 ở mục 4.4) và `90_comparison`, viết phần M3 ở mục 4.6,
  4.7.1, 4.7.2 (so sánh M1 với M3) và 4.7.3.
- Chốt mô hình cho app với Học (mục 4.7.4).
- Đọc chéo phần của một bạn khác trước khi ghép report.
- Lỗi khi chạy notebook 90 hoặc M4: nhắn mình kèm tên notebook, tên ô và thông báo lỗi.
