# ASSUMPTIONS AND LIMITATIONS

## 1. Giả định nghiệp vụ (Business & Technical Assumptions)
1. **Đơn vị tiền tệ:** Toàn bộ giá trị `price`, `freight_value`, `payment_value` được tính bằng **BRL (Brazilian Real)**.
2. **Định danh khách hàng:** `customer_unique_id` là mã định danh duy nhất của một người mua thực tế; `customer_id` chỉ là mã gắn với từng đơn hàng cụ thể.
3. **Định nghĩa GMV:** GMV được tính từ tổng `price` trong `olist_order_items_dataset` đối với các đơn hàng có `order_status = 'delivered'`, tách biệt hoàn toàn với phí vận chuyển (`freight_value`).
4. **Quy tắc xác định giao hàng trễ (Late Delivery):** Vì `order_estimated_delivery_date` trong dữ liệu Olist thường được lưu ở mốc `00:00:00`, việc so sánh trực tiếp timestamp sẽ đánh dấu sai các đơn giao trong đúng ngày dự kiến là giao trễ. Do đó, dự án thống nhất so sánh theo **ngày lịch**: `DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date)`.

---

## 2. Hạn chế của Dataset & Phạm vi phân tích (Limitations)
1. **Không có dữ liệu tài chính chi phí:** Thiếu giá vốn (COGS), chiết khấu sàn, chi phí vận hành và chi phí marketing $\rightarrow$ **Không thể tính Profit, Profit Margin, ROI, ROAS hoặc CAC**.
2. **Không có thông tin nhân khẩu học khách hàng:** Không có tuổi, giới tính, thu nhập; chỉ có vị trí địa lý (ZIP code prefix, City, State).
3. **Giới hạn quy kết đánh giá cho Nhà bán hàng (Multi-seller Orders):** Trong Olist, `order_reviews` gắn ở cấp **đơn hàng (`order_id`)**, không phải cấp từng sản phẩm hay từng nhà bán hàng. Nếu một đơn hàng có 2 nhà bán hàng khác nhau, việc quy điểm đánh giá 1 sao cho cả hai nhà bán hàng chỉ mang tính tham khảo và phải ghi chú rõ giới hạn này.
4. **Dữ liệu bị cắt theo thời gian (*Right-censored / Incomplete Boundary Months*):** Giai đoạn 2016–2018 có những tháng đầu/cuối không đủ dữ liệu cả tháng, ảnh hưởng đến so sánh MoM/YoY và Cohort Retention ở các tháng gần cuối.
5. **Tọa độ địa lý & Khoảng cách:** Bảng `geolocation` có nhiều tọa độ cho cùng một mã bưu chính (`geolocation_zip_code_prefix`). Nếu tính khoảng cách giữa Seller và Customer bằng công thức Haversine, đó chỉ là **khoảng cách đường chim bay**, không phải quãng đường vận chuyển thực tế qua các trạm trung chuyển.
6. **Tương quan không phải nhân quả:** Các phân tích giữa *Thời gian giao trễ* và *Điểm đánh giá thấp* phản ánh mức độ tương quan thống kê trong dữ liệu quan sát, không khẳng định quan hệ nhân quả tuyệt đối nếu thiếu thử nghiệm đối chứng (A/B Testing).
