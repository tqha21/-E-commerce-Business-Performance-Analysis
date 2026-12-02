# POWER BI DATA MODEL (STAR SCHEMA)

## 1. Kiến trúc mô hình (Fact Constellation / Star Schema)
Để phân tích đồng thời ở cấp **Đơn hàng** (trạng thái, giao hàng, đánh giá) và cấp **Chi tiết sản phẩm** (GMV, danh mục, nhà bán hàng) mà **không gây Fan-out (nhân bản doanh thu)**, mô hình sử dụng 2 bảng Fact chính liên kết qua các bảng Dimension dùng chung (*Conformed Dimensions*):

### Fact Tables
- **`FactOrders`** (`vw_fact_orders`): Grain = 1 dòng / `order_id`. Dùng để đếm `Total Orders`, `Delivered Orders`, tính `Delivery Days`, `Late Delivery Rate`.
- **`FactOrderItems`** (`vw_fact_order_items`): Grain = 1 dòng / `(order_id, order_item_id)`. Dùng để tính `Total GMV` (`SUM(price)`), `Total Freight`, `Items Sold`.
- **`FactPayments`** (`order_payments`): Grain = 1 dòng / `(order_id, payment_sequential)`.
- **`FactReviews`** (`order_reviews`): Grain = 1 dòng / `review_surrogate_id`.

### Dimension Tables
- **`DimDate`** (DAX Calculated Table từ `MIN(order_date)` đến `MAX(order_date)`): `Date`, `Year`, `Quarter`, `Month`, `MonthYear`, `DayOfWeek`, `IsWeekend`.
- **`DimCustomers`** (`vw_dim_customers`): `customer_id` (PK), `customer_unique_id`, `customer_state`, `customer_city`.
- **`DimProducts`** (`vw_dim_products`): `product_id` (PK), `product_category_name_english`.
- **`DimSellers`** (`vw_dim_sellers`): `seller_id` (PK), `seller_state`, `seller_city`.

---

## 2. Relationships & Filter Direction
| From (Many) | To (One) | Cardinality | Cross-Filter Direction | Status |
|---|---|---|---|---|
| `FactOrders[order_date]` | `DimDate[Date]` | Many-to-One (`*:1`) | Single | Active |
| `FactOrderItems[order_date]` | `DimDate[Date]` | Many-to-One (`*:1`) | Single | Active |
| `FactOrders[customer_id]` | `DimCustomers[customer_id]` | Many-to-One (`*:1`) | Single | Active |
| `FactOrderItems[product_id]` | `DimProducts[product_id]` | Many-to-One (`*:1`) | Single | Active |
| `FactOrderItems[seller_id]` | `DimSellers[seller_id]` | Many-to-One (`*:1`) | Single | Active |
| `FactOrderItems[order_id]` | `FactOrders[order_id]` | Many-to-One (`*:1`) | Single | Active |
| `FactReviews[order_id]` | `FactOrders[order_id]` | Many-to-One (`*:1`) | Single | Active |
| `FactPayments[order_id]` | `FactOrders[order_id]` | Many-to-One (`*:1`) | Single | Active |

**Quy tắc vàng chống Fan-out:** Tuyệt đối **không** bật *Bidirectional Filtering* giữa `FactOrders` và `FactReviews`/`FactPayments`. Khi lọc theo `DimDate` hoặc `DimCustomers`, bộ lọc chảy một chiều xuống các bảng Fact một cách độc lập.
