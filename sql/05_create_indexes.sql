-- ============================================================================
-- 05_create_indexes.sql
-- Purpose: Performance indexes on frequently joined and filtered columns.
-- ============================================================================
USE ecommerce_analytics;

CREATE INDEX idx_orders_status_purchase ON orders (order_status, order_purchase_timestamp);
CREATE INDEX idx_orders_customer ON orders (customer_id);
CREATE INDEX idx_customers_unique_id ON customers (customer_unique_id);
CREATE INDEX idx_customers_state ON customers (customer_state);
CREATE INDEX idx_items_product ON order_items (product_id);
CREATE INDEX idx_items_seller ON order_items (seller_id);
CREATE INDEX idx_products_category_en ON products (product_category_name_english);
CREATE INDEX idx_reviews_order_score ON order_reviews (order_id, review_score);
