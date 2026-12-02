# CV & INTERVIEW PREPARATION (DATA ANALYST INTERN / JUNIOR)

> **Lưu ý trung thực:** Các chỗ đánh dấu `[X]` bên dưới sẽ được điền bằng **số liệu thực tế đã kiểm chứng** ngay sau khi bạn tải 9 file CSV Olist và chạy `python -m src.run_pipeline` + các file `sql/07..14`. Tuyệt đối không tự bịa số liệu vào CV.

---

## 1. Nội dung đưa vào CV

### Phiên bản Tiếng Anh (Khuyên dùng cho CV IT/DA)
**E-commerce Business Performance Analysis (End-to-End BI Project)** | *Python, MySQL, Power BI, DAX, Excel*  
- Built an end-to-end analytics pipeline processing ~100K e-commerce orders across 9 relational tables (`Pandas`, `SQLAlchemy`, `PyMySQL`), enforcing schema validation, cleaning audit logs, and idempotent loading into **MySQL 8.x** (Staging & 3NF Core).
- Designed a **Star Schema** data model and standardized **KPI Dictionary** (separating GMV, Freight, and Payment Value) to prevent fan-out double counting across multi-item, multi-payment, and multi-review orders.
- Wrote 15+ analytical SQL scripts using CTEs and Window Functions (`RANK`, `LAG`, `NTILE`, `SUM OVER`) for MoM growth, Pareto ABC category analysis, **RFM segmentation**, and **Cohort retention**.
- Developed a 4-page **Power BI Dashboard** (Executive, Sales & Product, Customer Analytics, Logistics & CSAT) with custom **DAX** measures and cross-tool KPI reconciliation across Python, MySQL, Excel, and Power BI.

### Phiên bản Tiếng Việt
**Phân tích Hiệu quả Kinh doanh & Vận hành Thương mại Điện tử (End-to-End)** | *Python, MySQL, Power BI, DAX, Excel*  
- Xây dựng pipeline ETL bằng Python (`Pandas`, `SQLAlchemy`) xử lý 9 bảng dữ liệu (~100.000 đơn hàng), ghi nhận Cleaning Log, kiểm chứng Data Quality và nạp dữ liệu tự động vào **MySQL 8.x**.
- Thiết kế mô hình **Star Schema** và bộ **KPI Dictionary** chuẩn hóa (tách biệt GMV, Phí vận chuyển, Giá trị thanh toán), kiểm soát chặt Data Grain để tránh tính trùng doanh thu khi JOIN.
- Triển khai phân tích SQL nâng cao (CTE, Window Functions) cho tăng trưởng MoM, phân tích Pareto, phân khúc **RFM** và **Cohort Retention**.
- Xây dựng **Power BI Dashboard 4 trang** phục vụ 7 nhóm Stakeholder và đối chiếu khớp số liệu chéo giữa Python, MySQL, Excel và Power BI.

---

## 2. Bài giới thiệu dự án khi phỏng vấn (30 giây & 1 phút)

- **Bản 30 giây:**
  *"Em xây dựng một dự án phân tích hiệu quả kinh doanh thương mại điện tử trên bộ dữ liệu công khai của Olist gồm 9 bảng, gần 100.000 đơn hàng. Em không chỉ vẽ biểu đồ từ CSV mà xây dựng trọn vẹn luồng từ làm sạch bằng Python, thiết kế CSDL MySQL, viết SQL phân tích RFM/Cohort đến mô hình Star Schema và Dashboard 4 trang trên Power BI, có đối chiếu chéo số liệu giữa 4 công cụ để đảm bảo không sai lệch KPI."*

- **Bản 1 phút (Nhấn mạnh tư duy kỹ thuật + nghiệp vụ):**
  *"Trong dự án này, em đóng vai BI Analyst giải quyết bài toán theo dõi doanh thu, giữ chân khách hàng và vận chuyển giao nhận. Thách thức lớn nhất là dữ liệu có nhiều bảng 1-nhiều như `order_items`, `payments`, `reviews` — nếu JOIN bừa sẽ bị nhân bản doanh thu (fan-out). Em giải quyết bằng cách tách Data Grain rõ ràng trong MySQL Views và thiết kế Star Schema với 2 bảng Fact dùng chung Dimension trong Power BI. Ngoài ra, em xử lý lỗi mốc thời gian `00:00:00` của ngày giao dự kiến bằng cách so sánh theo ngày lịch để không đánh dấu nhầm đơn giao trong ngày là trễ, từ đó phân tích chính xác tác động của giao hàng trễ đến điểm đánh giá 1–2 sao."*

---

## 3. Bộ câu hỏi phỏng vấn cốt lõi & Hướng trả lời chuẩn

1. **`customer_id` và `customer_unique_id` khác nhau thế nào?**
   - Trong Olist, mỗi đơn hàng sinh ra một `customer_id` mới, còn `customer_unique_id` mới là mã định danh duy nhất của khách hàng. Nếu đếm `customer_id` để tính Repeat Purchase Rate sẽ luôn ra 0%.
2. **Tại sao không tính Lợi nhuận (Profit) trong dự án này?**
   - Vì dataset chỉ có giá bán (`price`) và phí ship (`freight_value`), không có giá vốn (COGS) hay chi phí marketing. Tự giả định chi phí là thiếu căn cứ nên em tách bạch **GMV**, **Freight** và **Payment Value**.
3. **Bạn tránh tính trùng doanh thu khi JOIN như thế nào?**
   - Xác định Data Grain trước khi JOIN; aggregate về cùng grain (`order_id`) bằng CTE trước khi nối các bảng khác nhau, và trong Power BI dùng Star Schema với quan hệ 1-nhiều một chiều thay vì nối trực tiếp hai bảng Fact.
4. **Tại sao cần dùng cả Python, MySQL, Excel và Power BI?**
   - Python mạnh về làm sạch, xử lý ngoại lệ, log tự động và EDA thống kê; MySQL lưu trữ quan hệ, kiểm soát ràng buộc và truy vấn tập trung; Power BI tối ưu cho Star Schema, DAX và tương tác; Excel dùng để kiểm tra chéo (KPI Reconciliation) độc lập.
