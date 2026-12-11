# Phân công Lab 01: Linear Regression Project

**Dataset:** Electric Vehicle Specs 2025 (Kaggle, `urvishahir/electric-vehicle-specifications-dataset-2025`).
**Biến cần dự đoán:** `range_km`, quãng đường xe đi được sau một lần sạc (km). **Nhóm:** 5 người.

## 1. Tóm tắt

Nhóm dự đoán range_km của xe điện từ thông số kỹ thuật bằng hồi quy tuyến tính. Mỗi thành viên làm 1 mô hình (đủ 5 mô hình, bằng số thành viên như đề yêu cầu) và nhận thêm một vai trò riêng. Ai làm mô hình nào thì tự viết phần của mô hình đó trong chương 3 và chương 4 của report.

| Thành viên | Vai trò riêng | Mô hình | Phần report tự viết |
|---|---|---|---|
| TV1 (Phúc) | Dữ liệu | M1: hồi quy đơn range ~ pin | Chương 1, chương 2; M1 ở chương 3 và 4 |
| TV2 (Loan) | Phương pháp và kiểm định | M2: log-log dạng vật lý | Mục 3.1; M2; phụ lục Adam (nếu làm) |
| TV3 (Học) | Ứng dụng | M3: đa biến dùng cho app | Chương 6; M3; video demo |
| TV4 (Minh) | So sánh tổng hợp | M4: có tương tác | Mục 4.1, 4.2, 4.4 (bản cuối; trước là 4.6–4.7); M4 |
| TV5 (Khải) | Biên tập và nộp bài | M5: Ridge và Lasso | Chương 5, tài liệu tham khảo, phụ lục, ghép report và nộp; M5 |

## 2. Thầy yêu cầu gì

### 2.1 Theo đề Lab 01

**Quy định chung**
- Làm theo nhóm đã đăng ký. Thành viên nào không tham gia sẽ bị 0 điểm bài này.
- Bài làm phải đúng yêu cầu của đề.
- Mọi tài liệu tham khảo phải được trích dẫn đầy đủ trong mục References của report.
- ChatGPT, GitHub Copilot và các công cụ AI chỉ được dùng để tham khảo; nội dung phải được xem lại và chỉnh cho đúng bài toán. Nếu bị phát hiện dùng AI quá mức hoặc nội dung sinh ra sai, có thể bị trừ tới 50% điểm tùy mức độ.
- Bài giống nhau, đạo văn hoặc sao chép bài có sẵn: 0 điểm toàn môn.

**Chọn và định nghĩa bài toán (mục 3.1 của đề)**
- Tự chọn một bài toán hồi quy.
- Giải thích rõ động lực: vì sao bài toán thú vị, liên quan hoặc hữu ích.
- Định nghĩa mục tiêu của bài toán một cách chính xác.
- Nêu rõ mô hình dự đoán cái gì, và dùng những biến (feature) nào làm đầu vào.

**Xây dựng mô hình (mục 3.2)**
- Hồi quy tuyến tính là phương pháp chính.
- Có thể thiết kế và so sánh nhiều mô hình hồi quy tuyến tính.
- Phải giải thích các quyết định thiết kế: vì sao chọn những biến này, những phép biến đổi này, biến thể mô hình này, và các lựa chọn đó phục vụ mục tiêu thế nào.
- Số mô hình hồi quy tuyến tính ít nhất bằng số thành viên. Nhóm 5 người cần ít nhất 5 mô hình.

**Đánh giá và diễn giải (mục 3.3)**
- Đánh giá mô hình bằng các chỉ số hồi quy phù hợp, ví dụ MAE, MSE, R².
- So sánh hiệu năng giữa các mô hình đã xây.
- Diễn giải chỉ dựa trên kết quả mô hình. Không dùng kiến thức chuyên ngành bên ngoài hoặc thông tin không thể hiện trong kết quả mô hình.
- Thảo luận các hệ số và chỉ số cho biết điều gì về dữ liệu và về mô hình.

**Ứng dụng (mục 3.4)** — làm một ứng dụng đơn giản cho phép người dùng:
- Nhập dữ liệu mới hoặc chỉnh giá trị các biến để nhận dự đoán từ mô hình đã train.
- Xem kết quả dự đoán ở dạng rõ ràng, dễ hiểu.
- Xem trực quan các xu hướng và quan hệ trong dữ liệu (biểu đồ, dashboard) để hiểu các biến đầu vào ảnh hưởng tới kết quả dự đoán thế nào.
- Không bắt buộc: xem thống kê tóm tắt hoặc hiệu năng mô hình (R², RMSE).

**Nộp bài (mục 4)** — một đại diện nộp file nén đặt tên `Group [Group-ID].zip`, gồm:
- Thư mục chứa dữ liệu, hoặc link tới dữ liệu.
- Thư mục mã nguồn, hoặc link GitHub.
- File môi trường (requirements.txt hoặc environment.yml) liệt kê đủ thư viện cần để chạy.
- Video demo ứng dụng.
- Report dạng PDF, khuyến nghị 10–20 trang.

Lưu ý khi nộp:
- Dữ liệu lớn có thể để trên server ngoài như Google Drive, nộp link công khai và link phải truy cập được ít nhất 2 năm. Code và report vẫn phải nộp trên Moodle.
- Link dữ liệu hoặc mã nguồn không truy cập được: **trừ 50% tổng điểm**.

**Report phải có (theo đề):** mô tả bài toán và động lực; mô tả dữ liệu (nguồn, tiền xử lý, trực quan hóa); thiết kế mô hình và giải thích; đánh giá và so sánh kết quả; kết luận và insight rút ra từ kết quả mô hình; mô tả ngắn ứng dụng (tính năng chính, giao diện, nhập và xuất, cách tích hợp mô hình đã train); tài liệu tham khảo.

### 2.2 Thầy dặn thêm trên lớp

| Lời dặn | Trả lời ở đâu | Phụ trách |
|---|---|---|
| Chọn dataset dạng bảng trên UCI hoặc Kaggle, ưu tiên bộ mới. | Đã xong: EV Specs 2025 | — |
| Đọc giáo trình Phân tích dữ liệu (Bùi Tiến Lên), mục II, chương 4, 5, 6; đọc thêm chương 7 (hồi quy đơn) và 8 (hồi quy bội). | — | Cả nhóm |
| Trọng tâm là phân tích dữ liệu, xem mô hình đó như thế nào và có dùng được hay không; không cần là mô hình tốt nhất. | Phần đánh giá từng mô hình (4.3); 4.4; chương 5 | Mỗi người; TV4; TV5 |
| Phân biệt loss của mô hình với độ lỗi thực tế; sai số e xấp xỉ phân phối chuẩn (chuẩn hóa thì xấp xỉ N(0,1)). | 3.1; mỗi mô hình báo lỗi trên dữ liệu chưa thấy và có Q-Q plot phần dư | TV2; mỗi người |
| Không phải bài toán nào cũng dùng được hồi quy tuyến tính, phải xem xét kỹ. | Chẩn đoán chung (4.2); 4.4.3 | Mỗi người; TV4 |
| Hồi quy đơn khác hồi quy bội. | 3.1; so sánh M1 với M3 ở 4.4.2 | TV2; TV4 |
| Sigmoid không có nghiệm dạng đóng nên mới dùng gradient descent. Tìm hiểu Adam và AdamW. | Phụ lục B | TV2 |

## 3. Khung report

Đề khuyến nghị 10–20 trang. File LaTeX tương ứng nằm trong `report/`. Bảng dưới là khung ban đầu; khi ghép report (10/12), TV5 tái cấu trúc chương 4 để rút gọn, **bản cuối 20 trang** (tính cả bìa, mục lục, tài liệu tham khảo và phụ lục), cấu trúc chương 4 ghi ngay dưới bảng.

| Chương | Nội dung | Người viết | Trang | File |
|---|---|---|---|---|
| 1. Bài toán và động lực | Động lực, mục tiêu, đầu vào/đầu ra, phạm vi | TV1 | ~1 | `chapters/ch1_problem.tex` |
| 2. Dữ liệu | Nguồn, kiểm chứng, thống kê target, tiền xử lý, trực quan hóa, rò rỉ và VIF, cách chia dữ liệu | TV1 | 3–4 | `chapters/ch2_data.tex` |
| 3.1 Phương pháp chung | OLS, giả định và cách kiểm tra, đơn vs bội, quy trình đánh giá, loss vs lỗi trên dữ liệu mới | TV2 | ~1 | `chapters/ch3/3_1_method.tex` |
| 3.2–3.6 Thiết kế M1–M5 | Công thức, biến, biến đổi, lý do thiết kế, câu hỏi | Mỗi người | ~0.5 mỗi mô hình | `chapters/ch3/3_x_Mx.tex` |
| 4.1–4.5 Kết quả M1–M5 | Theo mẫu chung ở mục 6 | Mỗi người | ~0.5 mỗi mô hình | `chapters/ch4/4_x_Mx.tex` |
| 4.6 So sánh | Bảng và biểu đồ so sánh | TV4 | ~0.5 | `chapters/ch4/4_6_comparison.tex` |
| 4.7 Thảo luận | Hệ số pin qua các mô hình, mô hình nào dùng được, chọn mô hình cho app | TV4 | ~1 | `chapters/ch4/4_7_discussion.tex` |
| 5. Kết luận và insight | Insight, LR dùng được đến đâu, hạn chế, hướng phát triển | TV5 | ~1 | `chapters/ch5_conclusion.tex` |
| 6. Ứng dụng | Tính năng, input/output, tích hợp mô hình, biểu đồ, cảnh báo ngoại suy | TV3 | ~2 | `chapters/ch6_application.tex` |
| Tài liệu tham khảo, phụ lục | References, bảng phân công, Adam/AdamW | TV5, TV2 | — | `references.bib`, `appendix/` |

**Chương 4 trong bản cuối** (thứ tự `\input` trong `chapters/ch4_evaluation.tex`):

| Mục | Nội dung | Người viết | File |
|---|---|---|---|
| 4.1 So sánh tổng quan | Bảng và hình so sánh 5 mô hình, loss train và lỗi thực tế, kiểm tra rò rỉ | TV4 | `chapters/ch4/4_6_comparison.tex` |
| 4.2 Chẩn đoán giả định | Bảng chẩn đoán và lưới hình phần dư, Q-Q của cả 5 mô hình | TV4, TV5 | `chapters/ch4/4_6_comparison.tex` |
| 4.3.1 M1 và M2 | Gộp chung một bảng hệ số, kiểm định | TV1, TV2 | `chapters/ch4/4_1_M1.tex` (`4_2_M2.tex` để trống) |
| 4.3.2 M3 | Bảng hệ số OLS và theo cụm | TV3 | `chapters/ch4/4_3_M3.tex` |
| 4.3.3 M4 | Độ dốc pin theo nhóm, bảng hệ số đầy đủ | TV4 | `chapters/ch4/4_4_M4.tex` |
| 4.3.4 M5 | Ridge, Lasso, độ nhạy | TV5 | `chapters/ch4/4_5_M5.tex` |
| 4.4 Thảo luận | Hệ số pin qua các mô hình, M1 so với M3, mô hình nào dùng được | TV4 | `chapters/ch4/4_7_discussion.tex` |

Mô hình dùng trong app (M3) do TV3 chốt và trình bày ở chương 6.

## 4. Năm mô hình

Số R² là kết quả baseline trong báo cáo chọn dataset, chỉ để tham khảo.

| Mô hình | Biến và dạng hàm | Câu hỏi mô hình trả lời | Phụ trách |
|---|---|---|---|
| M1. Hồi quy đơn | `range_km ~ pin` | Riêng dung lượng pin giải thích được bao nhiêu biến thiên của range (R² baseline 0,769)? Mỗi kWh pin ứng với thêm bao nhiêu km? | TV1 |
| M2. Log-log dạng vật lý | `log(range) ~ log(pin) + log(mức tiêu thụ)`; so với bản chỉ có `log(pin)` | Range có tỉ lệ thuận với pin và tỉ lệ nghịch với mức tiêu thụ như công thức range = pin ÷ mức tiêu thụ không? Kiểm định hệ số bằng 1 và −1 (R² baseline 0,931 trên thang log). | TV2 |
| M3. Đa biến cho app | `range ~` 8 biến người dùng tự nhập được: pin, tốc độ tối đa, 0–100 km/h, sạc DC, số chỗ, chiều dài, kiểu dẫn động, kiểu thân xe (biến giả) | Chỉ với thông số in trong brochure thì dự đoán tốt đến đâu (R² baseline 0,913)? Hệ số của pin khác gì so với M1? | TV3 |
| M4. Có tương tác | M3 + pin × kiểu thân xe, pin × kiểu dẫn động (có thể thêm số hạng bậc hai) | Mỗi kWh pin có cho thêm số km như nhau ở mọi kiểu xe không? | TV4 |
| M5. Ridge và Lasso | Đủ biến, kể cả biến giả theo hãng, đã chuẩn hóa; chọn λ bằng đánh giá chéo | Phạt hệ số có xử lý được đa cộng tuyến và nhiều biến giả không? Lasso giữ lại những biến nào? | TV5 |

Nếu nhóm muốn có thêm mô hình đa biến đầy đủ bằng OLS (R² baseline 0,957) để so với M5, TV5 chạy kèm làm mô hình đối chứng.

## 5. Phân công chi tiết theo người

### TV1: Dữ liệu (Phúc)
- **Mô hình:** M1, hồi quy đơn `range ~ pin`.
- **Việc riêng:** tải dataset và kiểm tra tên cột thật; làm sạch và tiền xử lý; EDA và các hình trực quan; dựng pipeline dùng chung cho cả nhóm (đọc dữ liệu, tiền xử lý, chia GroupKFold, hàm tính MAE, RMSE, R²); viết chương 1 và chương 2.
- **Bàn giao:** pipeline và dữ liệu đã làm sạch (làm đầu tiên, vì cả nhóm phụ thuộc vào nó); thư mục dữ liệu hoặc link Drive công khai; tiểu mục M1.

### TV2: Phương pháp và kiểm định (Loan)
- **Mô hình:** M2, log-log dạng vật lý, kèm kiểm định hệ số.
- **Việc riêng:** viết mục 3.1; viết hàm chẩn đoán dùng chung (bảng hệ số, hình phần dư, Q-Q plot, VIF, Jarque–Bera, Breusch–Pagan); tìm hiểu gradient descent, Adam, AdamW, nếu kịp thì huấn luyện M1 bằng Adam để so với nghiệm OLS, đưa vào phụ lục.
- **Bàn giao:** hàm chẩn đoán cho cả nhóm; mục 3.1; tiểu mục M2; phụ lục Adam (nếu làm).

### TV3: Ứng dụng (Học)
- **Mô hình:** M3, đa biến dùng cho app.
- **Việc riêng:** làm app (nhập biến, hiển thị range dự đoán kèm khoảng dự báo, biểu đồ ảnh hưởng của các biến, R² và RMSE, cảnh báo ngoại suy); lưu và nạp mô hình; quay video demo; viết chương 6.
- **Bàn giao:** mã nguồn app, video demo, chương 6, tiểu mục M3.

### TV4: So sánh tổng hợp (Minh)
- **Mô hình:** M4, có tương tác.
- **Việc riêng:** gom kết quả của cả 5 mô hình vào bảng và biểu đồ so sánh; viết mục 4.1, 4.2 và 4.4 (khung ban đầu: 4.6, 4.7); thống nhất với TV3 mô hình nào được đưa vào app.
- **Bàn giao:** bảng và hình so sánh, mục 4.1, 4.2, 4.4, tiểu mục M4 (4.3.3).

### TV5: Biên tập và nộp bài (Khải)
- **Mô hình:** M5, Ridge và Lasso (kèm OLS đầy đủ làm đối chứng nếu nhóm muốn).
- **Việc riêng:** viết chương 5; ghép report, thống nhất cách viết và định dạng, xuất PDF; tài liệu tham khảo và phụ lục bảng phân công; requirements.txt; kiểm tra link dữ liệu và link GitHub mở được; đóng gói `Group [Group-ID].zip` và nộp.
- **Bàn giao:** report PDF hoàn chỉnh, file zip nộp bài, tiểu mục M5.

## 6. Việc chung của cả nhóm

### Mẫu chung cho mỗi mô hình
Mỗi người trình bày mô hình của mình đúng theo mẫu này để chương 4 so sánh được (notebook `M_template.ipynb` và các file `report/chapters/ch4/4_x_Mx.tex` đã có sẵn khung):
1. Công thức mô hình và danh sách biến.
2. Bảng hệ số: hệ số, sai số chuẩn, t, p-value, khoảng tin cậy 95%.
3. R² và R² hiệu chỉnh trên dữ liệu train; AIC và BIC.
4. Kết quả đánh giá chéo: R², RMSE, MAE (trung bình ± độ lệch chuẩn qua 5 fold), sai số tính bằng km (nếu mô hình dùng log thì đổi ngược về km trước khi tính).
5. Hai hình: phần dư theo giá trị dự đoán, và Q-Q plot của phần dư.
6. Một đoạn diễn giải gồm 4 ý: độ khớp và độ tổng quát; ý nghĩa của hệ số chính ("khi các biến khác giữ nguyên"); chẩn đoán (phần dư, VIF); mô hình có dùng được không và khác gì mô hình trước.

### Quy ước dùng chung
- Dùng cùng pipeline của TV1, cùng seed, cùng cách chia GroupKFold. Không tự chia dữ liệu riêng.
- Diễn giải chỉ dựa trên kết quả mô hình, không thêm kiến thức bên ngoài.
- Code để chung một repo GitHub; mỗi mô hình một notebook riêng, đặt tên theo M1 đến M5.
- Tài liệu nào đã dùng thì thêm vào `report/references.bib`. AI chỉ dùng để tham khảo; nội dung phải tự kiểm tra lại.
- Mỗi người đọc chéo phần của một người khác trước khi ghép report.

## 7. Thứ tự làm
1. TV1 tải dữ liệu, làm sạch và dựng pipeline; TV2 viết hàm chẩn đoán dùng chung. Trong lúc chờ, cả nhóm đọc giáo trình.
2. Cả nhóm chạy mô hình song song; mỗi người viết tiểu mục mô hình của mình ở chương 3 và chương 4 theo mẫu chung.
3. TV4 gom kết quả và viết phần so sánh; TV3 làm app với mô hình đã chọn và quay video.
4. TV5 ghép report; cả nhóm đọc lại; TV5 đóng gói và nộp.

## 8. Checklist trước khi nộp
Xem [checklist_nop_bai.md](checklist_nop_bai.md).
