# Data Directory

- `raw/`: Chứa 9 file CSV gốc tải từ Kaggle (*Brazilian E-Commerce Public Dataset by Olist*). **Tuyệt đối không chỉnh sửa trực tiếp** và không đẩy file CSV gốc lên GitHub.
- `cleaned/`: Chứa dữ liệu sau khi làm sạch và chuẩn hóa kiểu dữ liệu từ Python.
- `processed/`: Chứa các bảng dữ liệu đã qua Feature Engineering (RFM, Cohort, Logistics metrics) phục vụ EDA và nạp vào MySQL/Power BI.
- `rejected/`: Chứa các bản ghi bị loại bỏ hoặc gắn cờ lỗi trong quá trình Data Cleaning & Validation để kiểm tra và đối chiếu.

## Nguồn dữ liệu
- **Tên:** Brazilian E-Commerce Public Dataset by Olist
- **URL:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **Danh sách 9 file cần đặt vào `data/raw/`:**
  1. `olist_orders_dataset.csv`
  2. `olist_order_items_dataset.csv`
  3. `olist_customers_dataset.csv`
  4. `olist_products_dataset.csv`
  5. `olist_order_payments_dataset.csv`
  6. `olist_order_reviews_dataset.csv`
  7. `olist_sellers_dataset.csv`
  8. `olist_geolocation_dataset.csv`
  9. `product_category_name_translation.csv`
