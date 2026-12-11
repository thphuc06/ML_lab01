# Checklist trước khi nộp

TV5 rà lại toàn bộ, tick khi đã kiểm tra. Cập nhật 11/12: các mục đã tick kèm căn cứ kiểm tra; mục còn trống là việc chưa làm.

## Nội dung
- [x] Ít nhất 5 mô hình hồi quy tuyến tính, mỗi mô hình có lý do thiết kế (chương 3, bảng 3.1).
- [x] Có MAE, MSE hoặc RMSE, R², và bảng so sánh giữa các mô hình (mục 4.1, bảng 4.1).
- [x] Có diễn giải hệ số và chỉ số, chỉ dựa trên kết quả mô hình (mục 4.3, 4.4; số liệu đã đối chiếu với `results/` và output notebook).
- [x] Mỗi mô hình có Q-Q plot phần dư và lỗi trên dữ liệu chưa thấy (CV) (mục 4.2, hình 4.2; bảng 4.1).
- [x] Có phần trả lời "hồi quy tuyến tính có dùng được không, đến đâu" (mục 4.4.3, chương 5).
- [x] Có so sánh hồi quy đơn (M1) với hồi quy bội (M3) (mục 4.4.2).
- [x] App nhập được giá trị mới, hiển thị dự đoán rõ ràng, có biểu đồ (đã chạy backend, thử các API và build frontend; giao diện xem ở video demo).

## Report
- [x] Report PDF 10–20 trang, đủ các mục theo đề (bản build 11/12: 20 trang, 0 lỗi, 0 tràn lề).
- [x] Không còn `\todo{...}` hay khung "chưa có" trong PDF.
- [x] Có tài liệu tham khảo (19 mục); mọi hình, bảng được nhắc tới trong bài.
- [x] Phụ lục bảng phân công đầy đủ (phụ lục A).
- [ ] Mỗi người đã đọc chéo phần của một người khác.

## Đóng gói
- [x] Thư mục dữ liệu hoặc link dữ liệu mở được (dữ liệu nằm trong `data/` của repo và của file zip).
- [x] Thư mục mã nguồn hoặc link GitHub mở được (repo public, mở được khi không đăng nhập).
- [x] `requirements.txt` đủ thư viện (đã thử cài trên môi trường Python 3.12 mới: `pip check` sạch, import đủ, đọc được dữ liệu).
- [x] Video demo ứng dụng (`submission/demo.mp4`).
- [ ] Build lại report từ `main` mới nhất ngay trước khi đóng gói (`.\scripts\build_report.ps1`); nếu PDF khác bản trong repo thì chép đè `report/Lab01_Nhom2_report.pdf` và commit.
- [ ] Tự tạo file nén `Group 2.zip` (tên theo mẫu `Group [Group-ID].zip` của đề), gồm: báo cáo PDF, video `submission/demo.mp4`, `requirements.txt`, thư mục `data/` và link GitHub của repo (thay cho thư mục mã nguồn). Một đại diện nộp lên Moodle.
