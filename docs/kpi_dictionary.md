# KPI DICTIONARY

Tài liệu chuẩn hóa định nghĩa, công thức, phạm vi và cách kiểm chứng cho toàn bộ KPI trong dự án.  
**Nguyên tắc chung:**
- Không gọi GMV là Lợi nhuận (Profit) hay Doanh thu thuần (Net Revenue).
- Tách biệt hoàn toàn **GMV** (`price`), **Freight Value** (`freight_value`) và **Payment Value** (`payment_value`).
- Luôn dùng phép chia an toàn (`DIVIDE` trong DAX, `NULLIF` trong SQL) để tránh chia cho 0.
- `customer_unique_id` là định danh khách hàng duy nhất (không dùng `customer_id`).

---

## 1. Sales KPIs

| KPI ID | KPI Name | Business Definition | Formula | Data Grain | Included / Excluded | Unit | Validation Method |
|---|---|---|---|---|---|---|---|
| **KPI-S01** | **Total GMV (Delivered)** | Tổng giá trị hàng hóa bán ra từ các đơn hàng giao thành công. | `SUM(order_items.price)` | Order Item | Include: `order_status = 'delivered'`. Exclude: `canceled`, `unavailable`, chưa giao. | BRL | Đối chiếu `SUM(price)` giữa Python, SQL `vw_sales_kpi`, Excel Pivot, Power BI Card. |
| **KPI-S02** | **Total Orders** | Tổng số đơn hàng phát sinh trên sàn (mọi trạng thái). | `COUNT(DISTINCT orders.order_id)` | Order | Include: Tất cả đơn hàng hợp lệ. | Orders | `COUNT(order_id)` trên bảng `orders`. |
| **KPI-S03** | **Delivered Orders** | Số đơn hàng đã giao thành công tới khách hàng. | `COUNT(DISTINCT order_id)` với `order_status = 'delivered'` | Order | Include: `order_status = 'delivered'`. | Orders | Kiểm tra tỷ lệ `Delivered / Total Orders`. |
| **KPI-S04** | **Average Order Value (AOV)** | Giá trị hàng hóa trung bình trên mỗi đơn hàng giao thành công. | `Total GMV (Delivered) / Delivered Orders` | Order | Tử số và mẫu số phải cùng phạm vi `order_status = 'delivered'`. | BRL | Kiểm tra không chia trực tiếp tổng GMV cho tổng đơn mọi trạng thái. |
| **KPI-S05** | **Total Items Sold** | Tổng số lượng đơn vị sản phẩm bán ra (đơn giao thành công). | `COUNT(order_items.order_item_id)` | Order Item | Include: `order_status = 'delivered'`. | Items | Đếm dòng bảng `order_items` join `orders` (`delivered`). |
| **KPI-S06** | **MoM GMV Growth (%)** | Tỷ lệ tăng trưởng GMV tháng hiện tại so với tháng liền trước. | `(GMV_t - GMV_{t-1}) / GMV_{t-1}` | Month | Cần gắn cờ/loại trừ tháng đầu & tháng cuối nếu dữ liệu không đủ ngày trong tháng. | % | So sánh hàm `LAG()` trong MySQL với `DATEADD(..., -1, MONTH)` trong DAX. |

---

## 2. Customer KPIs

| KPI ID | KPI Name | Business Definition | Formula | Data Grain | Included / Excluded | Unit | Validation Method |
|---|---|---|---|---|---|---|---|
| **KPI-C01** | **Unique Customers** | Số lượng khách hàng duy nhất đã đặt hàng. | `COUNT(DISTINCT customers.customer_unique_id)` | Customer | Không dùng `customer_id` (vì mỗi đơn hàng tạo 1 `customer_id` mới). | Customers | So sánh `COUNT(DISTINCT customer_unique_id)` trên Python & MySQL. |
| **KPI-C02** | **Repeat Customers** | Số khách hàng có từ 2 đơn hàng trở lên trong giai đoạn quan sát. | `COUNT(customer_unique_id WHERE COUNT(DISTINCT order_id) >= 2)` | Customer | Chỉ xét đơn hợp lệ (ưu tiên `delivered` hoặc loại `canceled`/`unavailable`). | Customers | Group by `customer_unique_id` HAVING `COUNT(DISTINCT order_id) >= 2`. |
| **KPI-C03** | **Repeat Purchase Rate (%)** | Tỷ lệ khách hàng quay lại mua từ lần thứ 2 trở lên. | `Repeat Customers / Unique Customers` | Customer | Cùng phạm vi trạng thái đơn hàng ở tử số và mẫu số. | % | Kiểm tra `<= 100%`. |
| **KPI-C04** | **Cohort Retention Rate (%)** | Tỷ lệ khách hàng trong cùng Cohort (tháng mua đầu) còn hoạt động ở tháng thứ `k`. | `Active Customers in Month k / Cohort Size (Month 0)` | Cohort-Month | Lưu ý các Cohort gần cuối giai đoạn bị giới hạn thời gian quan sát (*Right-censored*). | % | Đối chiếu Cohort Matrix giữa Python và SQL. |

---

## 3. Product & Seller KPIs

| KPI ID | KPI Name | Business Definition | Formula | Data Grain | Included / Excluded | Unit | Validation Method |
|---|---|---|---|---|---|---|---|
| **KPI-P01** | **Category GMV Contribution (%)** | Tỷ trọng đóng góp GMV của từng danh mục sản phẩm. | `Category GMV / Total GMV` | Category | Dùng `product_category_name_english` (gán `'unknown'` nếu thiếu). | % | Tổng các danh mục phải bằng 100%. |
| **KPI-P02** | **Active Sellers** | Số lượng nhà bán hàng có ít nhất 1 sản phẩm bán được. | `COUNT(DISTINCT order_items.seller_id)` | Seller | Include: `order_status = 'delivered'`. | Sellers | Kiểm tra trên `order_items` join `orders`. |

---

## 4. Logistics & Satisfaction KPIs

| KPI ID | KPI Name | Business Definition | Formula | Data Grain | Included / Excluded | Unit | Validation Method |
|---|---|---|---|---|---|---|---|
| **KPI-L01** | **Average Delivery Days** | Số ngày trung bình từ lúc đặt hàng đến lúc khách nhận được hàng. | `AVG(DATEDIFF(delivered_customer_date, purchase_timestamp))` | Order | Chỉ tính đơn `delivered` có đủ cả 2 mốc thời gian hợp lệ (`>= 0`). | Days | So sánh Mean và Median để tránh bị lệch do outlier. |
| **KPI-L02** | **Late Delivery Rate (%)** | Tỷ lệ đơn hàng giao trễ so với ngày dự kiến giao hàng. | `Late Orders / Delivered Orders with Valid Dates` | Order | **Quy tắc 00:00:** So sánh theo **ngày lịch (`DATE()`)**: `DATE(delivered_customer_date) > DATE(estimated_delivery_date)` để không đánh dấu nhầm đơn giao trong ngày dự kiến là trễ. | % | Kiểm tra mẫu số chỉ gồm đơn `delivered` có đủ 2 ngày. |
| **KPI-L03** | **On-time Delivery Rate (%)** | Tỷ lệ đơn hàng giao đúng hoặc sớm hơn ngày dự kiến. | `1 - Late Delivery Rate` | Order | Cùng mẫu số với `KPI-L02`. | % | `On-time % + Late % = 100%`. |
| **KPI-L04** | **Cancellation Rate (%)** | Tỷ lệ đơn hàng bị hủy trên tổng số đơn đặt hàng. | `Orders (status = 'canceled') / Total Orders` | Order | Phân biệt rõ `canceled` và `unavailable`. | % | Group by `order_status` trên bảng `orders`. |
| **KPI-L05** | **Freight-to-Merchandise Ratio** | Tỷ trọng phí vận chuyển trên giá trị hàng hóa. | `SUM(freight_value) / SUM(price)` | Order / Item | Include: `order_status = 'delivered'`. | % | Kiểm tra cả ở mức toàn sàn và theo Bang (`customer_state`). |
| **KPI-R01** | **Average Review Score** | Điểm đánh giá trung bình của khách hàng (thang 1–5). | `AVG(review_score)` | Review | Chỉ tính điểm hợp lệ trong khoảng `[1, 5]`. | Score (1–5) | Kiểm tra `MIN >= 1` và `MAX <= 5`. |
| **KPI-R02** | **Negative Review Rate (%)** | Tỷ lệ lượt đánh giá tiêu cực (1 hoặc 2 sao). | `COUNT(review_score IN (1, 2)) / COUNT(reviews)` | Review | Phân tích riêng mối liên hệ giữa đơn giao trễ và tỷ lệ đánh giá 1–2 sao. | % | Đối chiếu phân phối 1–5 sao giữa SQL và Power BI. |

---

## 5. Payment KPIs

| KPI ID | KPI Name | Business Definition | Formula | Data Grain | Included / Excluded | Unit | Validation Method |
|---|---|---|---|---|---|---|---|
| **KPI-M01** | **Total Payment Value** | Tổng giá trị thanh toán thực tế ghi nhận trong bảng `payments`. | `SUM(order_payments.payment_value)` | Payment | Lưu ý 1 đơn hàng có thể có nhiều dòng thanh toán (ví dụ: voucher + thẻ tín dụng). | BRL | Đối chiếu `SUM(payment_value)` với `SUM(price + freight_value)`. |
| **KPI-M02** | **Average Installments** | Số kỳ trả góp trung bình (thường xét cho `credit_card`). | `AVG(payment_installments)` | Payment | Kiểm tra giá trị `payment_installments = 0` nếu có trong dữ liệu thực tế. | Months/Times | Lọc theo `payment_type = 'credit_card'`. |
