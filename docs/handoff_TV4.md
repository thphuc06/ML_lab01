# Handoff từ TV4 (Minh): M4 và phần so sánh tổng hợp

Chào cả nhóm, phần của mình nằm trên nhánh `tv4-compare` (PR vào `main`). Mình cần mọi người lưu kết quả theo đúng
một số điểm dưới đây, để notebook so sánh `90_comparison` gom được cả 5 mô hình.
Đọc phần **Chung** trước, sau đó đọc phần **gửi riêng** có tên mình.

---

## Chung (cả nhóm đọc)

### 1. Đã có gì

> **Cập nhật 11/12 (sau khi Khải rút gọn report còn 20 trang và PR #12, #14):** số mục của report đã đổi. Mục 4.6 cũ
> nay là **4.1** (so sánh) và **4.2** (chẩn đoán chung), mục 4.4 cũ (M4) là **4.3.3**, mục 4.7 cũ là **4.4** (thảo luận,
> gồm 4.4.1–4.4.3); mục 4.7.4 "mô hình cho ứng dụng" đã chuyển sang chương 6. Các bảng trong report là bản gọn
> `compact_*`, sinh bằng `scripts/make_compact_tables.py`. Bảng dưới giữ trạng thái theo từng ngày để tra cứu.
>
> Thay đổi 11/12 của mình:
> - **Bảng hệ số đầy đủ của M4** (23 tham số; SE OLS, HC3, theo cụm) đưa vào mục 4.3.3 (bảng 4.5), thay cho bảng 5 biến
>   kiểm soát mà Loan thêm ở PR #13. Ô sinh bảng trong `M4_interaction.ipynb` nay ghi `report/tables/M4_coef_full.tex`;
>   file `M4_controls.tex` đã xoá vì không còn dùng. Số liệu giữ nguyên.
> - Notebook M4 và 90: sửa các chỗ nhắc số mục report cũ (4.4, 4.6, 4.7) theo số mục mới.
> - Theo kết quả rà soát nhóm, mình sửa thêm (file của bạn khác, các bạn xem lại giúp): **chương 1** thêm một câu về
>   đối tượng hưởng lợi (Phúc); **chương 2** bỏ đường dẫn `src/evrange/...`, ghi rõ thang tương quan và thang VIF kèm
>   trang giáo trình, trích scikit-learn cho ý tưởng GroupKFold (Phúc); **mục 3.1** sửa "sáu giả định [tr. 139]" thành
>   năm giả định Gauss–Markov (tr. 139) cộng điều kiện đa cộng tuyến (tr. 164–166), và tách hệ quả của tự tương quan
>   (tr. 143) với phương sai thay đổi (tr. 146) (Loan); **`references.bib`** đổi năm giáo trình 2021 → 2023 theo trang
>   bìa (Khải). Các số trang giáo trình đã đối chiếu trực tiếp với sách.
> - Report build **20 trang**, 0 lỗi, 0 overfull, không còn tham chiếu thiếu.
>
> **PR #15 đã merge (11/12).** Phần của TV4 hoàn tất: M4, notebook 90, mục 3.5, 4.1, 4.2, 4.3.3, 4.4. Việc còn lại của
> cả nhóm là đọc chéo; đóng gói và nộp là việc của TV5 (xem [checklist](checklist_nop_bai.md)).

| Thành phần | Trạng thái |
|---|---|
| `notebooks/M4_interaction.ipynb` | **Hoàn tất (06/12)**: chạy hết từ đầu với `diagnostics.py`, không còn ô `needs-tv2`. Có thêm kiểm định chênh lệch độ dốc (mục 4.2.1) và chẩn đoán phần dư theo giáo trình mục 8.3 (mục 5.3–5.5). **Chạy lại 07/12** sau khi có `M3.json`: ô cuối mục 3 báo khớp cả 6 số của M3 mà mục 4.4 trích (R² hiệu chỉnh, AIC, BIC, RMSE CV, MAE CV, hệ số pin); kết quả M4 không đổi |
| `notebooks/90_comparison.ipynb` | **Đã chạy với đủ 5 mô hình (07/12)**, mục 2 báo "Không phát hiện vấn đề." Thêm mục 6.2: bảng chẩn đoán từ `.json` của mọi mô hình, và Durbin–Watson, Jarque–Bera, VIF của M3 tính từ `results/models/M3.pkl` (nạp lại, không fit lại) |
| `results/metrics/M4.json`, `results/cv_predictions/M4.csv` | Kết quả M4 theo schema chung |
| `report/tables/M4_coef.tex`, `M4_fit.tex`, `M4_interaction_test.tex`, `M4_slopes.tex` | Bảng hệ số, độ khớp, kiểm định tương tác, độ dốc của pin theo nhóm (KTC thường và theo cụm) |
| `report/figures/M4/residuals_vs_fitted`, `qq`, `slopes` | Hình phần dư, Q-Q plot, độ dốc của pin theo nhóm |
| `report/tables/comparison*.tex`; `report/figures/comparison/cv_metrics`, `pred_vs_true`, `battery_coef` | Bảng và hình so sánh (đủ 5 mô hình) |
| Report mục 3.5 | Đã viết xong |
| Report mục 4.4 | **Đã viết xong (06/12), rút gọn 08/12**, không còn `\todo` |
| Report mục 4.6, 4.7 | **Đã viết xong với đủ 5 mô hình (07/12), rút gọn 08/12**, không còn `\todo`. Mục 4.7.4 "Mô hình dùng trong ứng dụng" được thêm lại (08/12) sau khi Học chốt dùng M3 cho ứng dụng; mục chỉ nêu dữ kiện từ kết quả mô hình và dẫn tới chương 6 |
| Rút gọn report (08/12) | Mục 3.5, 4.4, 4.6, 4.7 đã rút gọn câu chữ; các bảng và hình sau vẫn do notebook sinh ra nhưng **không còn đưa vào report**: `M4_interaction_test` (số $F$, $p$ đã có trong đoạn văn), `comparison/pred_vs_true`, `comparison_body_rmse`. Report build 47 trang (từ 50) |
| Report độc lập (08/12) | Phần của mình (3.5, 4.4, 4.6, 4.7) không còn nhắc notebook, tên file, tên thư viện (GroupKFold), tên biến trong code hay trích dẫn giáo trình kèm số trang (chỉ còn trích bài báo của các kiểm định). Để bảng và hình trong report cũng không lộ tên code, mình sửa `M4_interaction.ipynb` rồi chạy lại: bảng `M4_coef` có tiêu đề cột tiếng Việt (Hệ số, Sai số chuẩn, t, p, KTC 95% dưới/trên) thay cho `coef, std_err, p_value, ci_low, ci_high`, và chú giải hình `M4/slopes` viết "sai số chuẩn" thay cho "SE" và đặt dưới hình. Kết quả số (`M4.json`, `M4.csv`, các bảng khác) không đổi. Bảng hệ số của M1, M2, M3 (file của bạn khác) còn dùng tiêu đề cột kiểu code, các bạn nên đổi tương tự |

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

### 5. Các phát hiện khi so sánh 5 mô hình (notebook 90)

- RMSE CV: M5 26,3 km < M2 29,7 < M4 30,6 < M3 32,1 < M1 48,4. Theo cặp trên cùng 5 fold, M2 và M5 tốt hơn M4 ở 4/5 fold;
  M4 tốt hơn M3 ở 4/5 fold (một fold chỉ chênh 0,09 km; RMSE chênh 1,5 km, nhỏ hơn nhiều so với độ lệch chuẩn giữa các
  fold 4,7–5,5 km); M3 và M4 tốt hơn M1 ở cả 5 fold.
- **M1 so với M3** (mục 4.7.2): RMSE CV giảm 48,4 → 32,1 km, khoảng chênh R² giữa các fold 0,26 → 0,10; phần dư trung bình
  của 5 nhóm thân xe lớn (≥ 33 xe) nằm trong ±2,1 km ở M3 (M1: từ −85 đến +47 km). Hệ số pin giảm 4,48 → 4,21 km/kWh
  (khoảng 6%); hệ số của M1 vẫn nằm trong KTC 95% của M3 [3,92; 4,50]. RMSE của hatchback gần như không đổi ở M3
  (27,0 km) mà chỉ giảm ở M4 (15,9 km).
- **M2 và M5 dùng mức tiêu thụ điện**, M5 còn dùng hãng; M1, M3, M4 chỉ dùng 8 biến của ứng dụng (mục 3.1 của notebook 90).
- **Không có dấu hiệu lợi thế của M2, M5 đến từ rò rỉ** (mục 6.1): trên 20 xe có mức tiêu thụ suy ra từ range, M2 và
  M5 sai *nhiều hơn* trên các xe còn lại (dự đoán thấp hơn thực tế trung bình 41 km và 15 km), còn M3, M4 sai như nhau.
- Khoảng chênh RMSE CV − RMSE train tăng theo số tham số: M1 −0,6 km (2 tham số), M3 2,9 km (15), M4 4,2 km (23), M5
  6,4 km (50). RMSE train của M3 và M4 chênh 2,8 km, gần gấp đôi mức chênh 1,5 km trên dữ liệu chưa thấy.
- Chẩn đoán M3 (notebook 90 mục 6.2): Durbin–Watson 0,97 (xáo dòng: 1,99), Breusch–Pagan p = 0,016, Jarque–Bera 352
  (kurtosis 7,2), quan sát tách biệt nhất là Mercedes G 580 (z = −6,8), giống M4.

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
3. Mục 3.5 của mình trích bảng `M1_resid_body` và mục 4.7 trích Durbin–Watson của M1 (0,66), đều lấy từ output
   notebook M1.
4. Các gợi ý trong phần gửi Minh của `handoff_TV1.md` mình đã dùng hết: `M1.csv` cho hình so sánh, `M1_resid_body`
   làm lý do thiết kế M4 (mục 3.5), và độ dao động R² giữa các fold (mục 4.6: fold kém nhất của cả năm mô hình đều là
   fold nhiều van nhất). Notebook 90 đọc thẳng các file `.json` thay vì gọi `export.load_all_metrics()`, để vẫn chạy được
   khi mới chỉ có file `.csv`.

## Gửi riêng Loan (TV2)

1. ~~`diagnostics.py` đang chặn cả M1 lẫn M4~~: xong (PR #3). Notebook M4 chạy hết với các hàm của bạn; M4 cũng dùng
   `vif_table` thay cho hàm VIF riêng (kết quả trùng).
2. ~~Đối chiếu p-value Breusch–Pagan~~: `diagnose()` cho p = 0,0018, khớp con số ≈ 0,002 ở mục 4.4.
3. ~~`key_coef` của M2~~: đúng quy ước; notebook 90 đã đổi độ co giãn sang km/kWh (≈ 5,50 km/kWh tại giá trị trung bình,
   cao hơn rõ M1 4,48, M4 4,29, M5 4,20). Đây chỉ là quy đổi xấp xỉ tại một điểm; nếu bạn có cách giải thích chênh lệch
   này trong mục 4.2 thì báo mình để mục 4.7 viết thống nhất. Mục 6.1 của notebook 90 bổ sung cho
   phân tích độ nhạy của bạn: trên 20 xe có tỉ số trong [0,98; 1,02], M2 dự đoán thấp hơn thực tế trung bình 41 km.
4. Mục 4.7.3 nêu ba giả định (các quan sát độc lập và sai số không tương quan; phương sai không đổi; sai số phân phối
   chuẩn) cùng hệ quả khi vi phạm, viết như kiến thức phương pháp, không trích giáo trình và không đánh số giả định.
   Mục 3.1 của bạn nên nêu các giả định này với cùng cách gọi tên để report nhất quán.

## Gửi riêng Học (TV3)

1. ~~Đối chiếu M3~~: xong 07/12. `M3.json` của bạn khớp hoàn toàn với M3 mà notebook M4 dựng lại (R² hiệu chỉnh 0,918,
   AIC 4600,8, BIC 4663,3, RMSE CV 32,1 km, MAE CV 24,8 km, hệ số pin 4,21), nên mục 4.4 giữ nguyên. **Nếu sau này bạn
   đổi biến của M3, báo mình**: notebook M4 (ô cuối mục 3) sẽ báo "KHÔNG KHỚP".
2. **Lưu ý cho khoảng dự báo trong app** (M3 cũng nên kiểm tra): phần dư của M4 có phương sai thay đổi (độ lệch chuẩn
   14 km ở xe dự đoán thấp, 37 km ở xe dự đoán cao; notebook M4 mục 5.3). `get_prediction()` dùng một phương sai chung,
   nên khoảng dự báo 95% sẽ hơi rộng với xe nhỏ và hơi hẹp với xe pin lớn; nên ghi một câu trong chương 6.
3. ~~Chạy lại `90_comparison` khi có M3~~: xong 07/12; M3 đã vào bảng `comparison*.tex` và ba hình so sánh.
4. **`max_vif` = 20,5 trong `M3.json` không phải đa cộng tuyến thật**: đó là VIF của biến giả SUV khi nhóm tham chiếu
   mặc định là Coupe/Cabriolet (7 xe). Lấy SUV làm tham chiếu (`C(car_body_type, Treatment('SUV'))`, không đổi dự đoán) thì
   VIF lớn nhất chỉ còn 6,8 (thời gian tăng tốc); xem notebook 90 mục 6.2. Mục 4.3 nên ghi như vậy, mục 4.7.3 đã ghi.
5. Mục 4.7.3 có ghi bảng hệ số M3 chỉ dùng SE thông thường, nên các biến có p gần 0,05 (tốc độ tối đa 0,024, tăng tốc
   0,044, số chỗ 0,039) cần đọc thận trọng. Nếu bạn thêm SE theo cụm mẫu xe giống M1, M4
   (`smf.ols(FORMULA, data=df).fit(cov_type="cluster", cov_kwds={"groups": df[config.GROUP_COL]}, use_t=True)`) thì báo
   mình để sửa câu này.
6. Nhỏ: bảng `M3_fit` đang để RMSE, MAE 3 chữ số thập phân (M1, M4 để 1 chữ số); bảng hệ số M3 còn tên biến kiểu patsy
   (M1, M2, M4 dùng nhãn tiếng Việt). Notebook M3 nên chạy lại một lượt (Restart & Run All) vì số thứ tự ô đang nhảy
   (thiếu 5 và 9).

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
5. **Độ dài (cập nhật 08/12):** mình đã rút gọn phần của mình: mục 3.5 khoảng 1 trang, mục 4.4 khoảng 3 trang (từ
   4,5) tính cả bảng và hình, mục 4.6 khoảng 1,4 trang (từ 2), mục 4.7 khoảng 3 trang kể cả 4.7.4 (từ 3,5). Bảng hệ
   số M4 đã in nhỏ (`\scriptsize`). Vì mỗi mô hình ở 4.1–4.5 phải đủ bảng hệ số, bảng độ khớp và hai hình theo mẫu
   chung, muốn xuống 10–20 trang cần cắt đồng đều ở các phần còn lại (chương 2, 4.1–4.5, danh sách hình và bảng ở
   mục lục là file của bạn). Nếu cần cắt thêm ở phần của mình, nhắn mình trước khi cắt.
6. Đoạn văn của mình dùng dấu phẩy thập phân giống chương 2 và mục 4.1; bảng do code sinh ra vẫn dùng dấu chấm. Khi bạn
   chốt một kiểu cho cả report, mình sẽ sửa theo. Bảng `M4_fit` nay cùng định dạng với `M1_fit` (RMSE, MAE 1 chữ số).
7. Kết quả M5 khớp khi đọc từ notebook 90: RMSE train suy từ R² train là 19,9 km, đúng con số 19,88 km ở mục 4.5. Mục
   6.1 của notebook 90 cho số liệu cho câu "mức tiêu thụ có sẵn độc lập hay không" ở mục 4.5: trên 20 xe có mức tiêu
   thụ suy ra từ range, M5 dự đoán thấp hơn thực tế trung bình 15 km (không hưởng lợi từ nhóm xe này).
8. (Cập nhật 11/12: report nay 20 trang sau khi bạn rút gọn; mình đã thêm bảng hệ số M4 mà vẫn giữ 20 trang, và đổi
   năm giáo trình trong `references.bib` thành 2023.) Ghi chú cũ: report hiện build được 47 trang (08/12, sau khi mình rút gọn), không có tham chiếu lỗi. Còn 2 cảnh báo bảng tràn
   lề (một bảng ở mục 4.2 của M2 và một bảng ở mục 4.3 của M3, đều không thuộc phần của mình).

---

## TV4 còn làm gì tiếp

- ~~Khi có `diagnostics.py`: chạy lại notebook M4, viết nhận xét phần dư và Q-Q ở mục 4.4~~: xong 06/12.
- ~~Khi có kết quả M2, M5: chạy lại `90_comparison`, viết phần M2, M5 ở mục 4.6, 4.7~~: xong 06/12.
- ~~Khi có kết quả M3: chạy lại notebook M4 và `90_comparison`, viết phần M3 ở mục 4.6, 4.7.1, 4.7.2, 4.7.3~~: xong 07/12.
- ~~Thêm lại mục 4.7.4 khi Học chốt mô hình cho ứng dụng; rút gọn mục 3.5, 4.4, 4.6, 4.7~~: xong 08/12.
- ~~Đưa bảng hệ số đầy đủ của M4 vào report; sửa các lỗi rà soát ở chương 1, 2, mục 3.1 và `references.bib`~~: xong 11/12.
- Đọc chéo phần của một bạn khác trước khi nộp.
- Lỗi khi chạy notebook 90 hoặc M4: nhắn mình kèm tên notebook, tên ô và thông báo lỗi.
