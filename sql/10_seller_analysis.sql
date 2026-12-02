
-- ============================================================================
-- 10_seller_analysis.sql
-- Purpose: Seller Performance, Concentration, and Delivery Risk
-- ============================================================================
USE ecommerce_analytics;

-- Q9: Top 15 Sellers by GMV & Late Delivery Rate
WITH seller_orders AS (
    SELECT
        oi.seller_id,
        o.order_id,
        SUM(oi.price) AS seller_order_gmv,
        MAX(
            CASE
                WHEN o.order_delivered_customer_date IS NOT NULL
                 AND o.order_estimated_delivery_date IS NOT NULL
                 AND DATE(o.order_delivered_customer_date) > DATE(o.order_estimated_delivery_date)
                THEN 1 ELSE 0
            END
        ) AS is_late
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY oi.seller_id, o.order_id
)
SELECT
    s.seller_id,
    s.seller_state,
    COUNT(DISTINCT so.order_id) AS delivered_orders,
    ROUND(SUM(so.seller_order_gmv), 2) AS gmv_brl,
    ROUND(AVG(so.is_late) * 100.0, 2) AS late_delivery_rate_pct
FROM seller_orders so
JOIN sellers s ON so.seller_id = s.seller_id
GROUP BY s.seller_id, s.seller_state
ORDER BY gmv_brl DESC
LIMIT 15;
