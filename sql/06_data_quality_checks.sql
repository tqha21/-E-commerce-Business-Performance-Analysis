-- ============================================================================
-- 06_data_quality_checks.sql
-- Purpose: Verify row counts, key uniqueness, and monetary totals after ETL.
-- ============================================================================
USE ecommerce_analytics;

-- 1. Row counts across all core tables
SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'sellers', COUNT(*) FROM sellers
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL SELECT 'order_payments', COUNT(*) FROM order_payments
UNION ALL SELECT 'order_reviews', COUNT(*) FROM order_reviews;

-- 2. Check for orphan orders without items (expected for some canceled/unavailable orders)
SELECT o.order_status, COUNT(*) AS orders_without_items
FROM orders o
LEFT JOIN order_items oi ON o.order_id = oi.order_id
WHERE oi.order_id IS NULL
GROUP BY o.order_status;

-- 3. Monetary reconciliation: Order Items (price + freight) vs Payments
WITH item_totals AS (
    SELECT order_id, SUM(price + freight_value) AS expected_total
    FROM order_items
    GROUP BY order_id
),
payment_totals AS (
    SELECT order_id, SUM(payment_value) AS paid_total
    FROM order_payments
    GROUP BY order_id
)
SELECT
    COUNT(*) AS orders_with_mismatch,
    ROUND(SUM(ABS(COALESCE(i.expected_total, 0) - COALESCE(p.paid_total, 0))), 2) AS total_abs_diff
FROM item_totals i
JOIN payment_totals p ON i.order_id = p.order_id
WHERE ABS(i.expected_total - p.paid_total) > 0.05;
