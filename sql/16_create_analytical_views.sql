-- ============================================================================
-- 16_create_analytical_views.sql
-- Purpose: Clean Star-Schema-ready Analytical Views for Power BI Import.
-- ============================================================================
USE ecommerce_analytics;

CREATE OR REPLACE VIEW vw_fact_orders AS
SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    c.customer_state,
    c.customer_city,
    o.order_status,
    DATE(o.order_purchase_timestamp) AS order_date,
    o.order_purchase_timestamp,
    o.order_approved_at,
    o.order_delivered_carrier_date,
    o.order_delivered_customer_date,
    o.order_estimated_delivery_date,
    TIMESTAMPDIFF(HOUR, o.order_purchase_timestamp, o.order_approved_at) AS approval_hours,
    DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp) AS delivery_days,
    CASE
        WHEN o.order_status = 'delivered'
         AND o.order_delivered_customer_date IS NOT NULL
         AND o.order_estimated_delivery_date IS NOT NULL
         AND DATE(o.order_delivered_customer_date) > DATE(o.order_estimated_delivery_date)
        THEN 1
        WHEN o.order_status = 'delivered'
         AND o.order_delivered_customer_date IS NOT NULL
         AND o.order_estimated_delivery_date IS NOT NULL
        THEN 0
        ELSE NULL
    END AS is_late_delivery
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id;

CREATE OR REPLACE VIEW vw_fact_order_items AS
SELECT
    oi.order_id,
    oi.order_item_id,
    oi.product_id,
    oi.seller_id,
    o.customer_id,
    o.order_status,
    DATE(o.order_purchase_timestamp) AS order_date,
    oi.price,
    oi.freight_value
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id;

CREATE OR REPLACE VIEW vw_dim_products AS
SELECT
    product_id,
    product_category_name,
    product_category_name_english,
    product_weight_g,
    product_photos_qty
FROM products;

CREATE OR REPLACE VIEW vw_dim_sellers AS
SELECT
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state
FROM sellers;

CREATE OR REPLACE VIEW vw_dim_customers AS
SELECT
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
FROM customers;
