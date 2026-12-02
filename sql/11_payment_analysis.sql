-- ============================================================================
-- 11_payment_analysis.sql
-- Purpose: Payment Methods, Installments, Multi-payment Orders
-- ============================================================================
USE ecommerce_analytics;

-- Q10: Payment Method Popularity (Transactions vs Distinct Orders)
SELECT
    payment_type,
    COUNT(*) AS payment_transactions,
    COUNT(DISTINCT order_id) AS distinct_orders,
    ROUND(SUM(payment_value), 2) AS total_payment_value_brl,
    ROUND(AVG(payment_value), 2) AS avg_payment_value_brl,
    ROUND(AVG(payment_installments), 2) AS avg_installments,
    ROUND(SUM(payment_value) * 100.0 / SUM(SUM(payment_value)) OVER (), 2) AS value_share_pct
FROM order_payments
GROUP BY payment_type
ORDER BY total_payment_value_brl DESC;

-- Q11: Orders Using Multiple Payment Methods
SELECT
    payment_method_count,
    COUNT(*) AS order_count
FROM (
    SELECT order_id, COUNT(DISTINCT payment_type) AS payment_method_count
    FROM order_payments
    GROUP BY order_id
) t
GROUP BY payment_method_count
ORDER BY payment_method_count;
