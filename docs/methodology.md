# METHODOLOGY

## 1. Quy trình triển khai (CRISP-DM + BI Lifecycle)
Dự án kết hợp **CRISP-DM** (Cross-Industry Standard Process for Data Mining) với quy trình **Business Intelligence** chuẩn doanh nghiệp:
1. **Business Understanding:** Tiếp nhận yêu cầu từ 7 nhóm Stakeholder $\rightarrow$ lập Business Question Matrix.
2. **Data Understanding & Profiling:** Kiểm tra schema, kiểu dữ liệu, null, trùng lặp, cardinality và data grain thực tế của 9 bảng Olist.
3. **Data Preparation & Validation:** Làm sạch có kiểm soát (`CleaningLog`), tách bản ghi lỗi vào `rejected/`, tạo đặc trưng (Logistics intervals, RFM) và chạy Data Quality Framework (`PASS`/`WARNING`/`FAIL`).
4. **Database & ETL:** Thiết kế MySQL 3NF (`staging` $\rightarrow$ `core`) với PK/FK/Index, nạp dữ liệu idempotent bằng SQLAlchemy + PyMySQL.
5. **Analysis & Modeling:** Truy vấn SQL nghiệp vụ (CTE, Window Functions), Python EDA & thống kê, thiết kế Star Schema và DAX Measures trong Power BI.
6. **Verification & Delivery:** Đối chiếu KPI chéo giữa Python, MySQL, Excel và Power BI; tổng hợp Insights có bằng chứng và Action Plan.

---

## 2. Phương pháp xử lý kỹ thuật cốt lõi
- **Kiểm soát Data Grain:** Không JOIN trực tiếp các bảng 1-nhiều (`order_items`, `order_payments`, `order_reviews`) trước khi tổng hợp về cùng grain `order_id`.
- **Quy tắc giao hàng trễ:** So sánh theo ngày lịch `DATE(delivered) > DATE(estimated)` để loại bỏ sai số do mốc `00:00:00` của ngày dự kiến.
- **Phân khúc RFM:** Sử dụng `customer_unique_id` trên tập đơn `delivered`; dùng ngày tham chiếu `MAX(order_purchase_timestamp) + 1 day` thay cho ngày hiện tại vì đây là dữ liệu lịch sử.
