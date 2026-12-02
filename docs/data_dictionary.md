# DATA DICTIONARY (OLIST E-COMMERCE DATASET)

Tài liệu mô tả cấu trúc 9 bảng dữ liệu gốc, kiểu dữ liệu mục tiêu trong MySQL, khóa chính/khóa ngoại và Data Grain.

## 1. Tổng quan Data Grain & Khóa

| Bảng | Data Grain (1 dòng = ...) | Primary Key | Foreign Keys |
|---|---|---|---|
| `olist_orders_dataset` | 1 đơn hàng (`order_id`) | `order_id` | `customer_id` $\rightarrow$ `customers` |
| `olist_order_items_dataset` | 1 dòng sản phẩm trong đơn (`order_id`, `order_item_id`) | `(order_id, order_item_id)` | `order_id`, `product_id`, `seller_id` |
| `olist_customers_dataset` | 1 bản ghi khách hàng gắn theo đơn (`customer_id`) | `customer_id` | — |
| `olist_products_dataset` | 1 sản phẩm (`product_id`) | `product_id` | `product_category_name` |
| `olist_sellers_dataset` | 1 nhà bán hàng (`seller_id`) | `seller_id` | — |
| `olist_order_payments_dataset` | 1 lượt thanh toán (`order_id`, `payment_sequential`) | `(order_id, payment_sequential)` | `order_id` |
| `olist_order_reviews_dataset` | 1 bản ghi đánh giá (`review_surrogate_id` trong Core) | `review_surrogate_id` (Core) | `order_id` |
| `olist_geolocation_dataset` | 1 cặp tọa độ theo mã bưu chính | Không đặt PK duy nhất | — |
| `product_category_name_translation` | 1 danh mục sản phẩm | `product_category_name` | — |

---

## 2. Phân biệt các mã định danh quan trọng
- **`customer_id` vs `customer_unique_id`:** `customer_id` được sinh mới cho *mỗi đơn hàng*; `customer_unique_id` mới là mã định danh duy nhất của một người mua. Mọi phân tích Repeat Purchase Rate, RFM và Cohort phải dùng `customer_unique_id`.
- **`(order_id, order_item_id)`:** Một đơn hàng có thể chứa nhiều sản phẩm hoặc nhiều đơn vị của cùng sản phẩm (`order_item_id` = 1, 2, 3...), nên khóa chính của `order_items` là khóa kết hợp.
- **`review_id`:** Trong Olist, một `review_id` có thể gắn với nhiều `order_id` nếu khách đánh giá gộp, vì vậy Core DB sử dụng `review_surrogate_id` (`AUTO_INCREMENT`) làm Primary Key thay vì ép `review_id` là duy nhất.

---

## 3. Chi tiết cột quan trọng & Quy tắc chất lượng

| Table | Column | Target Type (MySQL) | Nullable | Business Meaning & Quality Rule |
|---|---|---|---|---|
| `orders` | `order_id` | `VARCHAR(64)` | NO | Mã đơn hàng duy nhất (PK). |
| `orders` | `order_status` | `VARCHAR(32)` | NO | Trạng thái (`delivered`, `canceled`, `unavailable`, `shipped`...). |
| `orders` | `order_purchase_timestamp` | `DATETIME` | NO | Thời điểm khách đặt đơn. |
| `orders` | `order_delivered_customer_date` | `DATETIME` | YES | Thời điểm khách nhận hàng (NULL hợp lý nếu đơn chưa giao hoặc hủy). |
| `orders` | `order_estimated_delivery_date` | `DATETIME` | YES | Ngày dự kiến giao hàng (thường lưu ở mốc `00:00:00`). |
| `order_items` | `price` | `DECIMAL(12,2)` | NO | Giá bán sản phẩm (BRL), `>= 0`. Dùng tính GMV. |
| `order_items` | `freight_value` | `DECIMAL(12,2)` | NO | Phí vận chuyển của item (BRL), `>= 0`. Tách biệt khỏi GMV. |
| `customers` | `customer_zip_code_prefix` | `CHAR(5)` | NO | 5 chữ số đầu mã bưu chính (giữ số `0` ở đầu bằng `zfill(5)`). |
| `order_payments` | `payment_value` | `DECIMAL(12,2)` | NO | Giá trị thanh toán của lượt thanh toán, `>= 0`. |
| `order_reviews` | `review_score` | `TINYINT` | NO | Điểm đánh giá từ `1` đến `5`. |
