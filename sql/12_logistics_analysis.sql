-- ============================================================================
-- 12_logistics_analysis.sql
-- Purpose: Delivery Stages, On-time vs Late Rate, Freight Ratio by State
-- Note: Uses calendar-day comparison DATE(delivered) > DATE(estimated)
--       to avoid flagging same-day deliveries as late due to 00:00:00 estimates.
-- ============================================================================
USE ecommerce_analytics;

-- Q12: Overall Logistics Performance (Delivered Orders with Valid Timestamps)
SELECT
    COUNT(*) AS valid_delivered_orders,
    ROUND(AVG(TIMESTAMPDIFF(HOUR, order_purchase_timestamp, order_approved_at)), 2) AS avg_approval_hours,
    ROUND(AVG(DATEDIFF(order_delivered_carrier_date, order_approved_at)), 2) AS avg_handover_days,
    ROUND(AVG(DATEDIFF(order_delivered_customer_date, order_delivered_carrier_date)), 2) AS avg_transit_days,
    ROUND(AVG(DATEDIFF(order_delivered_customer_date, order_purchase_timestamp)), 2) AS avg_total_delivery_days,
    ROUND(
        SUM(CASE WHEN DATE(order_delivered_customer_date) > DATE(order_estimated_delivery_date) THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS late_delivery_rate_pct,
    ROUND(
        SUM(CASE WHEN DATE(order_delivered_customer_date) <= DATE(order_estimated_delivery_date) THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS on_time_delivery_rate_pct
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL;

-- Q13: Late Delivery Rate & Freight-to-Merchandise Ratio by Customer State
WITH order_logistics AS (
    SELECT
        o.order_id,
        c.customer_state,
        CASE WHEN DATE(o.order_delivered_customer_date) > DATE(o.order_estimated_delivery_date) THEN 1 ELSE 0 END AS is_late,
        DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp) AS delivery_days,
        SUM(oi.price) AS order_gmv,
        SUM(oi.freight_value) AS order_freight
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
    GROUP BY o.order_id, c.customer_state, o.order_delivered_customer_date, o.order_estimated_delivery_date, o.order_purchase_timestamp
)
SELECT
    customer_state,
    COUNT(*) AS delivered_orders,
    ROUND(AVG(delivery_days), 2) AS avg_delivery_days,
    ROUND(AVG(is_late) * 100.0, 2) AS late_delivery_rate_pct,
    ROUND(SUM(order_freight) * 100.0 / NULLIF(SUM(order_gmv), 0), 2) AS freight_to_gmv_pct
FROM order_logistics
GROUP BY customer_state
HAVING COUNT(*) >= 100
ORDER BY late_delivery_rate_pct DESC;
