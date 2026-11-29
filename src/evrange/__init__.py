"""Code dùng chung cho Lab 01: dự đoán range_km của xe điện bằng hồi quy tuyến tính.

Module:
    config       đường dẫn, seed, tên cột chuẩn                  (TV1)
    data         đọc, làm sạch, nạp dữ liệu sạch                  (TV1)
    cv           GroupKFold theo mẫu xe, chạy đánh giá chéo       (TV1)
    metrics      MAE, MSE, RMSE, R², đổi log về km                (TV1)
    diagnostics  bảng hệ số, phần dư, Q-Q, VIF, JB, BP            (TV2)
    export       lưu kết quả, bảng .tex, hình, mô hình            (TV1)

Cách dùng trong notebook:
    from evrange import config, data, cv, metrics, diagnostics, export
"""
