# CV & INTERVIEW PREPARATION (DATA ANALYST INTERN / JUNIOR)

> Toàn bộ số liệu dưới đây đã được **kiểm chứng trực tiếp** từ 9 file CSV Olist qua `src/run_pipeline.py` và `src/analyze_and_plot.py`.

---

## 1. Nội dung đưa vào CV

### Phiên bản Tiếng Anh (Khuyên dùng cho CV IT/DA)
**E-commerce Business Performance Analysis (End-to-End BI Project)** | *Python, MySQL, Power BI, DAX, Excel*  
- Built an end-to-end analytics pipeline processing **99,441 e-commerce orders** across 9 relational tables (`Pandas`, `SQLAlchemy`, `PyMySQL`), passing **11/11 data quality checks**, removing 261K duplicate geolocation rows, and preserving 100% of raw GMV (`13.59M BRL`).
- Designed a **Star Schema** data model and standardized **KPI Dictionary** (separating **13.22M BRL** delivered GMV, **2.20M BRL** freight, and payment value) to prevent fan-out double counting across multi-item and multi-review orders.
- Conducted SQL & Python EDA revealing that **18 of 74 categories** drive **80% of GMV**, **credit cards** account for **78.34%** of payment value, and repeat purchase rate stands at **3.00%** across **93,358** unique customers.
- Quantified logistics impact on CSAT using calendar-day delivery logic: late orders (**6.77%**) averaged **2.27/5.0** review score (**62.41%** 1–2 star rate) vs. **4.29/5.0** (**9.28%**) for on-time deliveries (Mann-Whitney U, $p < 0.0001$).

### Phiên bản Tiếng Việt
**Phân tích Hiệu quả Kinh doanh & Vận hành Thương mại Điện tử (End-to-End)** | *Python, MySQL, Power BI, DAX, Excel*  
- Xây dựng pipeline ETL bằng Python (`Pandas`, `SQLAlchemy`) xử lý **99.441 đơn hàng** qua 9 bảng dữ liệu, đạt **11/11 tiêu chí Data Quality**, loại bỏ 261.831 dòng tọa độ trùng lặp và bảo toàn 100% giá trị hàng hóa gốc.
- Thiết kế mô hình **Star Schema** và bộ **KPI Dictionary** chuẩn hóa (tách biệt **13,22 triệu BRL** GMV giao thành công và **2,20 triệu BRL** phí vận chuyển), kiểm soát Data Grain tránh tính trùng doanh thu khi JOIN.
- Phân tích SQL & Python chỉ ra **18/74 danh mục** đóng góp **80% GMV**, tỷ lệ khách quay lại chỉ đạt **3,00%** trên **93.358** khách hàng duy nhất, và thẻ tín dụng chiếm **78,34%** tổng giá trị thanh toán.
- Chứng minh tác động của giao trễ (**6,77%**): đơn trễ có điểm đánh giá trung bình tụt xuống **2,27/5,0** (**62,41%** đánh giá 1–2 sao) so với **4,29/5,0** (**9,28%**) của đơn đúng hạn ($p < 0,0001$).

---

## 2. Bài giới thiệu dự án khi phỏng vấn (30 giây & 1 phút)

- **Bản 30 giây:**
  *"Em xây dựng một dự án phân tích hiệu quả kinh doanh thương mại điện tử trên bộ dữ liệu Olist gồm 9 bảng, 99.441 đơn hàng. Em xử lý trọn vẹn luồng từ làm sạch bằng Python (đạt 11/11 kiểm thử chất lượng), thiết kế CSDL MySQL, phân tích SQL/EDA đến Star Schema và Dashboard Power BI. Kết quả nổi bật nhất em tìm ra là dù tỷ lệ giao trễ chỉ 6,77%, điểm đánh giá trung bình của đơn trễ tụt từ 4,29 xuống 2,27 sao và tỷ lệ đánh giá tiêu cực tăng từ 9,28% lên 62,41%."*

- **Bản 1 phút (Nhấn mạnh tư duy kỹ thuật + nghiệp vụ):**
  *"Trong dự án này, em đóng vai BI Analyst giải quyết bài toán theo dõi doanh thu, giữ chân khách hàng và vận chuyển giao nhận trên 99.441 đơn hàng (13,22 triệu BRL GMV). Thách thức kỹ thuật lớn nhất là dữ liệu có nhiều bảng 1-nhiều như `order_items`, `payments`, `reviews` — nếu JOIN trực tiếp sẽ bị nhân bản doanh thu (fan-out). Em giải quyết bằng cách kiểm soát Data Grain trong MySQL Views và thiết kế Star Schema với 2 bảng Fact dùng chung Dimension. Ngoài ra, em xử lý lỗi mốc `00:00:00` của ngày giao dự kiến bằng cách so sánh theo ngày lịch, và dùng kiểm định Mann-Whitney U để chứng minh giao trễ kéo tỷ lệ đánh giá 1–2 sao lên 62,41%, đồng thời phát hiện tỷ lệ khách quay lại toàn sàn chỉ đạt 3,00%."*

---

## 3. Bộ câu hỏi phỏng vấn cốt lõi & Hướng trả lời chuẩn

1. **`customer_id` và `customer_unique_id` khác nhau thế nào?**
   - Trong Olist, mỗi đơn hàng sinh ra một `customer_id` mới, còn `customer_unique_id` mới là mã định danh duy nhất của khách hàng. Nếu đếm `customer_id` để tính Repeat Purchase Rate sẽ ra 0%, còn dùng `customer_unique_id` cho ra kết quả chính xác là **3,00%** (2.801 / 93.358 khách hàng).
2. **Tại sao không tính Lợi nhuận (Profit) trong dự án này?**
   - Vì dataset chỉ có giá bán (`price`) và phí ship (`freight_value`), không có giá vốn (COGS) hay chi phí marketing. Tự giả định chi phí là thiếu căn cứ nên em tách bạch **GMV (13,22M BRL)**, **Freight (2,20M BRL)** và **Payment Value**.
3. **Bạn tránh tính trùng doanh thu khi JOIN như thế nào?**
   - Xác định Data Grain trước khi JOIN; aggregate về cùng grain (`order_id`) bằng CTE trước khi nối các bảng khác nhau, và trong Power BI dùng Star Schema với quan hệ 1-nhiều một chiều thay vì nối trực tiếp hai bảng Fact.
4. **Insight quan trọng nhất bạn rút ra là gì và bạn đề xuất gì?**
   - Tỷ lệ đánh giá tiêu cực ở đơn giao trễ là **62,41%** (so với **9,28%** đúng hạn), đặc biệt tại các bang xa như **AL (21,41% trễ)**. Em đề xuất thiết lập cảnh báo SLA khâu bàn giao vận chuyển (`> 48h`) và hiệu chỉnh ngày dự kiến giao sát thực tế hơn.
