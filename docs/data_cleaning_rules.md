# DATA CLEANING RULES

Tài liệu quy định các quy tắc làm sạch dữ liệu được cài đặt trong `src/clean.py`.

| Rule ID | Table | Column(s) | Issue | Action | Rationale |
|---|---|---|---|---|---|
| **CL-01** | `orders` | Timestamp columns | Lưu dạng string | Parse sang `datetime64`, giữ nguyên `NaT` cho đơn chưa giao/hủy | Không xóa dòng thiếu ngày giao vì đó là trạng thái hợp lệ (`canceled`, `shipped`...). |
| **CL-02** | `order_items` | `price`, `freight_value` | Giá trị âm (`< 0`) | Tách sang `data/rejected/rejected_order_items.csv` | Giá hàng hóa và phí ship không thể âm. |
| **CL-03** | `customers`, `sellers`, `geolocation` | `*_zip_code_prefix` | Mất số `0` ở đầu khi đọc dạng số | Chuyển string và `zfill(5)` | Mã bưu chính Brazil cần đủ 5 ký tự để map địa lý chính xác. |
| **CL-04** | `products` | `product_category_name` | Tên tiếng Bồ Đào Nha / `NULL` | Left join `category_translation`, fallback `'unknown'` | Không loại bỏ sản phẩm thiếu danh mục để bảo toàn tổng GMV. |
| **CL-05** | `order_payments` | `payment_value` | Giá trị âm (`< 0`) | Tách sang `data/rejected/rejected_payments.csv` | Thanh toán âm là dữ liệu bất thường. |
| **CL-06** | `order_reviews` | `review_score` | Điểm ngoài `[1, 5]` | Tách sang `data/rejected/rejected_reviews.csv` | Thang điểm Olist chỉ từ 1 đến 5 sao. |
| **CL-07** | `geolocation` | Toàn bộ cột | Dòng trùng lặp hoàn toàn | `drop_duplicates()` | Bảng geolocation gốc chứa nhiều dòng trùng hoàn toàn. |
| **CL-08** | All | Monetary outliers | Đơn giá trị rất cao | **Giữ nguyên** (không xóa theo IQR/Z-score) | Trong TMĐT, đơn giá trị cao (đồ điện tử, nội thất) là giao dịch hợp lệ. |
