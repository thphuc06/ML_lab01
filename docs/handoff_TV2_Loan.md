# Bàn giao môi trường và công việc cho Loan (TV2)

Ngày chuẩn bị: 01/12/2026. Repo: https://github.com/thphuc06/ML_lab01

> **Cập nhật 09/12/2026:** bảng mục 1 là trạng thái lúc setup (01/12), đã cũ. Hiện tại: thư viện đã cài,
> `diagnostics.py` và M2 đã vào `main` (PR #3); mục 3.1, 3.3, 4.2 và phụ lục B (Adam/AdamW) đã viết xong và
> nằm trong PR tiếp theo của nhánh `tv2-method`. Kiến thức phụ lục B ở mục 8.
>
> **Cập nhật 11/12/2026 (trạng thái cuối):** mọi việc trong checklist mục 4 đã xong (PR #3, #10 và #13, gộp qua #14, đã vào `main`);
> các ô chưa tick bên dưới là trạng thái lúc setup. Report bản cuối 20 trang: M2 nằm ở mục 4.3.1 (gộp với M1), mục 3.1
> giữ trích giáo trình kèm số trang (đã đối chiếu với sách) và build bằng XeLaTeX + BibTeX, không dùng biber.

## 1. Trạng thái trên máy (lúc setup 01/12)

| Thành phần | Trạng thái đã kiểm tra |
|---|---|
| Thư mục | `E:\UNIVERSITY\Nam3\ML\LAB\01` |
| Mã nguồn | Clone từ `origin/main`, commit `fa240c3` |
| Nhánh làm việc | Đã tạo và chuyển sang `tv2-method` ở local |
| Python | 3.13.16, đáp ứng yêu cầu Python >= 3.11 của repo |
| Môi trường | Đã tạo `.venv`; hiện chỉ có pip, chưa cài dependencies |
| Cài thư viện | Chưa hoàn tất: sandbox chặn PyPI; yêu cầu cấp quyền tải thư viện bị từ chối |
| Dữ liệu sạch | Đã kiểm tra trực tiếp: 477 dòng, 19 cột, 162 `model_group` |
| Điều kiện lấy log | Cả `range_km`, `battery_kwh`, `efficiency_wh_km` đều dương trên dữ liệu sạch |
| Kiểm tra tĩnh | 7 file Python trong `src/evrange` parse cú pháp thành công |
| LaTeX | Có lệnh `xelatex` và `biber`; chưa build report, chưa xác minh đủ package/font |
| Chạy notebook | Chưa chạy được do chưa cài thư viện; chưa xác nhận tương thích runtime |
| GitHub | Chưa push, chưa mở PR; chưa xác minh quyền push của tài khoản Loan |

## 2. Tiếp tục setup

Mở PowerShell ở thư mục repo, chạy khi máy được phép truy cập PyPI:

```powershell
Set-Location 'E:\UNIVERSITY\Nam3\ML\LAB\01'
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -c "from evrange import data, cv, metrics, diagnostics, export; print(data.load_clean().shape)"
.\.venv\Scripts\python.exe -m jupyterlab
```

Kết quả đọc dữ liệu mong đợi: `(477, 19)`. Trong VS Code chọn interpreter/kernel
`.venv\Scripts\python.exe`. Có thể gọi trực tiếp interpreter như trên mà không cần
đổi execution policy hay kích hoạt PowerShell script. Không cần cài frontend để làm TV2.

Đọc theo thứ tự: `docs/quy_uoc.md`, phần gửi Loan trong `docs/handoff_TV1.md`,
`docs/phan_cong.md`, notebook `M1_simple.ipynb` làm mẫu.

## 3. Phạm vi Loan phụ trách

| File | Công việc |
|---|---|
| `src/evrange/diagnostics.py` | Hàm chẩn đoán dùng chung, ưu tiên cao nhất |
| `notebooks/M2_loglog.ipynb` | M2, kiểm định hệ số, so sánh bản chỉ có log(pin), xuất kết quả |
| `report/chapters/ch3/3_1_method.tex` | Phương pháp chung, OLS, giả định, CV, loss và lỗi dự báo |
| `report/chapters/ch3/3_3_M2.tex` | Thiết kế M2, lựa chọn biến và biến đổi |
| `report/chapters/ch4/4_2_M2.tex` | Kết quả và diễn giải M2 |
| `notebooks/91_appendix_adam.ipynb`, `report/appendix/B_adam.tex` | Phần Adam/AdamW nếu kịp |

Giữ nguyên API TV1. Thay đổi file của người khác cần trao đổi hoặc ghi chú trong PR.
Mọi người được thêm tài liệu đã dùng vào `report/references.bib` theo quy ước repo.

## 4. Checklist công việc theo thứ tự

- [x] Clone repo, xác định phân công và tạo nhánh `tv2-method`.
- [x] Tạo `.venv`, kiểm tra dữ liệu và điều kiện lấy log.
- [ ] Cài dependencies, chạy `pip check`, kiểm tra import và chọn kernel.
- [ ] **Ưu tiên 1: hoàn thiện 8 hàm trong `diagnostics.py`.**
  Giữ hợp đồng bên dưới để M1 và các mô hình khác sử dụng được ngay.
- [ ] Kiểm tra chẩn đoán trên OLS M1: bảng hệ số khớp statsmodels, hình trả về Figure,
  kiểm định trả đúng khóa; VIF không tính hằng số như một feature.
  Kiểm tra thêm ma trận một biến và ma trận đa cộng tuyến để xử lý tình huống biên rõ ràng.
- [ ] Bàn giao API diagnostics cho Phúc để Phúc chạy lại M1; ghi kết quả kiểm tra trong PR.
- [ ] **Ưu tiên 2: hoàn thiện M2.** Fit log-log đầy đủ và bản chỉ log(pin), dùng cùng
  `data.load_clean()` và `cv.cross_validate()` của nhóm.
- [ ] Quyết định và giải thích có dùng smearing hay không. Nếu dùng, hệ số smearing
  trong mỗi fold chỉ lấy từ phần dư train của fold đó; dự đoán OOF phải đổi về km.
- [ ] Kiểm định riêng hệ số log(pin) = 1, log(efficiency) = -1 và kiểm định đồng thời;
  xuất bảng `M2_tests.tex`, diễn giải dựa trên kết quả.
- [ ] Phân tích độ nhạy khi loại xe có `battery*1000/(efficiency*range)` nằm trong
  `[0.98, 1.02]` theo bàn giao TV1. Ghi rõ mẫu bị loại và kết quả thay đổi;
  giữ kết quả trên toàn dữ liệu làm kết quả chung để so sánh M1–M5.
- [ ] Điền `key_coef` của pin và xuất bảng `M2_fit` (notebook hiện còn TODO).
- [ ] **Ưu tiên 3: viết report** mục 3.1, 3.3, 4.2; lấy bảng/hình từ notebook,
  phân biệt R² train thang log với metric CV thang km, diễn giải hệ số dạng co giãn.
- [x] **Tùy thời gian:** Adam/AdamW và so sánh M1 bằng Adam với nghiệm OLS;
  không để phần tùy chọn chặn việc bàn giao diagnostics và M2. *(Xong 09/12, chưa commit; kiến thức ở mục 8.)*
- [ ] Restart kernel, chạy toàn bộ M2 từ đầu; rà đầu ra và build report theo hướng dẫn repo.
- [ ] Rà diff, commit đúng phạm vi, push nhánh và mở PR vào `main`.

## 5. Hợp đồng diagnostics cần giữ nguyên

| Hàm | Đầu ra |
|---|---|
| `coef_table(res)` | DataFrame index tên biến; cột `coef, std_err, t, p_value, ci_low, ci_high` |
| `fit_stats(res)` | dict `r2, adj_r2, aic, bic, n_obs, n_params` |
| `plot_residuals_vs_fitted(fitted, resid, title="")` | `matplotlib.figure.Figure` |
| `plot_qq(resid, standardize=True, title="")` | `matplotlib.figure.Figure` |
| `vif_table(X)` | DataFrame `feature, vif`, giảm dần; X đầu vào chưa có hằng số |
| `jarque_bera(resid)` | dict `stat, p_value, skew, kurtosis` |
| `breusch_pagan(resid, exog)` | dict `stat, p_value`; exog có hằng số |
| `diagnose(res)` | dict `jarque_bera_p, breusch_pagan_p, max_vif` |

Hiện cả 8 hàm đều `raise NotImplementedError`. Đây là công việc Loan sẽ thực hiện,
chưa được tính là đã hoàn tất trong lần setup này.

## 6. Đầu ra để nghiệm thu và bàn giao tiếp

- `results/metrics/M2.json`: đúng schema `docs/quy_uoc.md`, có hệ số pin và diagnostics.
- `results/cv_predictions/M2.csv`: `row_id, fold, y_true, y_pred`, dự đoán bằng km.
- `report/tables/M2_coef.tex`, `M2_fit.tex`, `M2_tests.tex`.
- `report/figures/M2/residuals_vs_fitted.pdf`, `qq.pdf`.
- Các tiểu mục report của Loan đã điền, không còn TODO thuộc phần đã nhận hoàn thành.
- Phúc nhận API diagnostics; Minh nhận metrics/OOF; Khải nhận các phần report.
  Loan hoặc người điều phối chủ động thông báo sau khi kiểm tra; chưa có thông báo nào được gửi.

## 7. Git khi bắt đầu buổi tiếp theo

Sau khi commit hoặc xử lý xong thay đổi hiện có:

```powershell
git fetch origin
git switch tv2-method
git merge origin/main
git status
```

Trước commit, xem `git diff` và chọn đúng các file Loan phụ trách bằng `git add <file>`.
Không commit `.venv`, bí mật hoặc file build. Sau khi commit và sẵn sàng bàn giao:

```powershell
git push -u origin tv2-method
```

Mở PR vào `main`, ghi phần đã làm, cách kiểm tra, đầu ra và phần còn thiếu.
Không đổi danh tính Git toàn máy; Loan dùng tài khoản và thông tin tác giả của mình khi commit.

## 8. Kiến thức phụ lục B: Gradient descent, Adam, AdamW

Phần này để Loan nắm được nội dung phụ lục B, đủ để trả lời khi thầy hỏi.
File liên quan: `notebooks/91_appendix_adam.ipynb` (tính toán), `report/appendix/B_adam.tex` (bài viết),
`report/figures/adam/loss_curves.pdf`, `report/tables/B_adam_cond.tex`, `report/tables/B_adam_compare.tex`.
Chạy lại: mở notebook 91, Restart & Run All (khoảng vài giây). Mọi số dưới đây lấy từ output của notebook.

### 8.1 Vì sao cần gradient descent (trả lời lời dặn "sigmoid không có nghiệm dạng đóng")

- Hồi quy tuyến tính: loss `L(w) = 1/(2n) · Σ (y_i − x_iᵀw)²` là hàm **bậc hai** của w. Đạo hàm bằng 0 cho
  hệ phương trình tuyến tính `XᵀX w = Xᵀy` → giải ra luôn `w = (XᵀX)⁻¹Xᵀy`. Đây là **nghiệm dạng đóng**, không cần lặp.
- Hồi quy logistic: `p = σ(xᵀw)`, `σ(z) = 1/(1+e^{−z})`. Đạo hàm bằng 0 có σ bên trong → không giải ra w bằng
  công thức. Phải **lặp**: bắt đầu từ một w, đi từng bước theo hướng làm loss giảm. Đó là gradient descent và các biến thể.
- Phụ lục chạy các thuật toán lặp trên **M1** (`range ~ pin`) vì M1 đã có nghiệm OLS đúng để đối chiếu:
  hệ số chặn **61,78 km**, hệ số pin **4,475 km/kWh**.

### 8.2 Gradient descent (GD)

Công thức: `w_t = w_{t−1} − η · ∇L(w_{t−1})`, với `∇L(w) = −(1/n) Xᵀ(y − Xw)`; η là **learning rate (lr)**.

Hai ý quan trọng:

1. **lr có giới hạn trên.** Với loss bậc hai, Hessian là `H = XᵀX/n`. GD chỉ hội tụ khi `η < 2/λ_max(H)`
   (λ_max là trị riêng lớn nhất). lr lớn hơn → mỗi bước "nhảy quá" cực tiểu, càng lúc càng xa → **phân kỳ**.
2. **Số điều kiện quyết định tốc độ.** Số điều kiện = `λ_max/λ_min`. lr bị khóa bởi λ_max, nhưng hướng ứng với λ_min
   chỉ giảm được một lượng khoảng `η·λ_min` mỗi vòng → nếu λ_max ≫ λ_min thì có hướng gần như không nhúc nhích.
   Hình dung: loss là một thung lũng rất hẹp và dài, GD bị dội qua lại giữa hai vách thay vì đi dọc đáy thung lũng.

Số liệu M1 (bảng B.1):

| | λ_min | λ_max | Số điều kiện | lr tối đa của GD |
|---|---|---|---|---|
| Thang gốc (kWh, km) | 0,0696 | 5905 | ≈ 85 000 | 0,000339 |
| Chuẩn hóa x, y | 1 | 1 | 1 | 2 |

Vì sao thang gốc tệ: pin trung bình khoảng 70 kWh, nên cột pin trong X lớn hơn cột hằng số (toàn số 1) rất nhiều →
hai hướng có độ cong chênh nhau ~85 000 lần. **Chuẩn hóa** (trừ trung bình, chia độ lệch chuẩn) làm hai cột cùng thang
và không tương quan → số điều kiện = 1, thung lũng tròn đều, GD đi thẳng tới đáy.

Kết quả (bảng B.2):
- Thang gốc, lr = 3,5e-4 (vượt ngưỡng 3,39e-4 một chút) → **phân kỳ**, hệ số chạy ra vô cùng.
- Thang gốc, lr = 3e-4 (dưới ngưỡng) → ổn định nhưng sau **50 000 vòng** hệ số chặn mới đạt **40,1 km** (OLS: 61,8).
  Hướng có λ_min gần trùng với hệ số chặn nên hệ số chặn đi rất chậm.
- Chuẩn hóa, lr = 0,1 → về đúng OLS sau **72 vòng** và đứng yên ở đó.

Bài học: với GD, **chuẩn hóa biến đầu vào** gần như bắt buộc; lr chọn theo độ cong của loss.

Đổi hệ số từ thang chuẩn hóa về đơn vị gốc (notebook có hàm `to_orig`): nếu `ỹ = w0 + w1·x̃` với
`x̃ = (x − x̄)/s_x`, `ỹ = (y − ȳ)/s_y` thì `β1 = w1·s_y/s_x`, `β0 = ȳ + s_y·w0 − β1·x̄`.

### 8.3 Adam

Ý tưởng: mỗi tham số có "lr riêng", tự điều chỉnh theo lịch sử gradient của chính nó.

```
m_t = β1·m_{t−1} + (1−β1)·g_t          # trung bình trượt của gradient   ("đà", momentum)
v_t = β2·v_{t−1} + (1−β2)·g_t²         # trung bình trượt của gradient²  (độ lớn gradient)
m̂_t = m_t/(1−β1^t),  v̂_t = v_t/(1−β2^t) # hiệu chỉnh độ chệch
w_t = w_{t−1} − η · m̂_t / (√v̂_t + ε)
```

Từng thành phần làm gì:

| Thành phần | Vai trò | Giá trị mặc định (Kingma & Ba, 2015) |
|---|---|---|
| η (lr) | Độ dài bước, **gần đúng bằng η theo đơn vị của tham số** | 0,001 |
| β1 | Nhớ hướng gradient các bước trước → đi mượt, bớt dội qua lại | 0,9 (nhớ khoảng 10 bước) |
| β2 | Nhớ độ lớn gradient → chia nhỏ bước cho tham số có gradient lớn | 0,999 (nhớ khoảng 1000 bước) |
| ε | Tránh chia cho 0 | 1e-8 |
| Hiệu chỉnh độ chệch | m, v khởi tạo bằng 0 nên các bước đầu bị kéo về 0; chia cho `1−β^t` để bù | — |

Điểm mấu chốt: `m̂/√v̂` có độ lớn khoảng 1 bất kể gradient lớn hay nhỏ → bước đi ≈ η cho **mọi** tham số. Vì thế
Adam **ít nhạy với thang đo** hơn GD: trên thang gốc, Adam lr = 0,1 về đúng OLS sau ~**6 400 vòng**, trong khi GD
50 000 vòng vẫn chưa tới. Thực tế thường giữ β1, β2, ε mặc định và **chỉ dò η**.

Chọn lr cho Adam (thang chuẩn hóa, 3 000 vòng):

| lr | Số vòng tới sát OLS | Nhận xét |
|---|---|---|
| 0,001 (mặc định) | ~2 560 | Chậm: hệ số cần đi ~0,88 mà mỗi bước chỉ ~0,001; hết 3 000 vòng hệ số chặn còn lệch 0,02 km |
| 0,01 | 235 | Cân bằng |
| 0,1 | 76 | Nhanh nhất nhưng dao động quanh nghiệm |

**Hạn chế cần biết:** với lr cố định, Adam **không đứng yên** ở nghiệm. Gần nghiệm, gradient g → 0 nên v̂ cũng → 0,
tỉ số `m̂/√v̂` vẫn cỡ 1 → bước đi vẫn cỡ η, đi quá nghiệm, loss bật lên rồi lại giảm. Đó là các "cột" dao động trong
hình B.1 (sau ~10⁴ vòng ở hình a, sau ~1 000 vòng ở hình b) và là lý do bảng B.2 có cột "Max 10% cuối". GD thì
khác: gradient → 0 nên bước đi → 0 tự nhiên. Cách xử lý trong thực hành: **giảm lr dần** theo vòng lặp.

### 8.4 AdamW: khác Adam ở đâu

Muốn phạt hệ số lớn (như Ridge) có hai cách:

- **Phạt L2 trong Adam:** cộng `λw` vào gradient. Nhưng sau đó gradient bị chia cho `√v̂` → tham số có gradient lớn
  bị phạt **ít hơn**, tham số gradient nhỏ bị phạt **nhiều hơn**. Mức phạt không đồng đều, không đúng ý định.
- **AdamW (Loshchilov & Hutter, 2019)**: làm bước Adam bình thường, rồi trừ riêng `η·λ·w` ("weight decay tách rời").
  Mọi tham số bị kéo về 0 **cùng một tỉ lệ**.

Hệ quả: với λ > 0, AdamW giải một bài toán **có phạt**, không phải OLS → không hội tụ về nghiệm OLS. Kết quả M1
(λ = 0,01): hệ số pin 4,474, hệ số chặn 61,91 km, loss cao hơn OLS một chút. Liên hệ: giống tinh thần của Ridge ở M5
(đánh đổi một chút độ khớp lấy hệ số nhỏ hơn).

### 8.5 Đọc hình B.1 và bảng B.2

- Trục tung: `(loss − loss OLS)/loss OLS`, thang log. Đường **chạm đáy 10⁻¹⁶** = trùng OLS đến sai số làm tròn máy.
  Trục hoành: số vòng, thang log.
- Hình (a), thang gốc: GD lr 3e-4 đi xuống rồi gần như **nằm ngang** (kẹt ở hướng λ_min); GD lr 3,5e-4 **đi lên**
  (phân kỳ); Adam đi xuống tới đáy rồi có dải dao động.
- Hình (b), chuẩn hóa: GD xuống đáy sớm nhất và nằm yên; Adam lr nhỏ xuống chậm; AdamW dừng lại **trên** đáy (vì có phạt).
- Bảng B.2: "Loss cuối" = chênh lệch ở vòng cuối; "Max 10% cuối" = chênh lệch lớn nhất trong 10% số vòng cuối (bắt
  được dao động); "Số vòng tới OLS" = vòng đầu tiên chênh lệch < 10⁻⁶.

### 8.6 Kết luận và câu hỏi thầy có thể hỏi

Kết luận phụ lục: với M1, GD và Adam (lr phù hợp) cho **cùng hệ số** với nghiệm dạng đóng → hệ số OLS trong report
không phụ thuộc cách giải. Với hồi quy tuyến tính, nghiệm dạng đóng vẫn tốt nhất (chính xác, không phải chọn lr hay số
vòng). GD/Adam cần khi không có nghiệm dạng đóng; lúc đó chuẩn hóa dữ liệu và chọn lr ảnh hưởng trực tiếp tới kết quả.

| Câu hỏi | Trả lời ngắn |
|---|---|
| Sao hồi quy tuyến tính không cần GD? | Loss bậc hai → đạo hàm bằng 0 là hệ tuyến tính → nghiệm `(XᵀX)⁻¹Xᵀy`. |
| Sao logistic cần GD? | Điều kiện đạo hàm bằng 0 chứa sigmoid, không giải ra w bằng công thức. |
| lr lớn quá thì sao? Nhỏ quá thì sao? | Lớn hơn `2/λ_max` → phân kỳ; nhỏ quá → hội tụ rất chậm. |
| Sao phải chuẩn hóa trước khi chạy GD? | Giảm số điều kiện (M1: 85 000 → 1), GD từ 50 000 vòng chưa tới → 72 vòng. |
| Adam chọn tham số bao nhiêu? | β1 = 0,9, β2 = 0,999, ε = 1e-8 giữ mặc định; dò η (thử 0,001; 0,01; 0,1). Với M1 chuẩn hóa, 0,01 là cân bằng. |
| β1, β2 để làm gì? | β1: trung bình hướng gradient (đà); β2: trung bình độ lớn gradient để chia bước cho từng tham số. |
| Sao cần hiệu chỉnh độ chệch? | m, v khởi tạo bằng 0 nên các bước đầu bị kéo về 0; chia `1−β^t` để bù. |
| Adam khác AdamW? | Adam + L2: phạt bị chia cho √v̂ nên không đều. AdamW: trừ `ηλw` riêng, mọi tham số bị kéo về 0 như nhau. |
| Sao AdamW không ra đúng OLS? | Vì có weight decay, nó tối ưu loss có phạt, không phải loss OLS. |
| Sao Adam cứ dao động ở cuối? | lr cố định + `m̂/√v̂` cỡ 1 khi gradient nhỏ → bước không nhỏ dần; cần giảm lr theo thời gian. |
