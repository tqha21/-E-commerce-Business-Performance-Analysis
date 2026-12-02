-- ============================================================================
-- 07_sales_analysis.sql
-- Purpose: Executive & Sales KPIs (GMV, Orders, AOV, MoM Growth, Running Total)
-- ============================================================================
USE ecommerce_analytics;

-- Q1: Overall Executive Summary (Delivered Scope)
SELECT
    COUNT(DISTINCT o.order_id) AS delivered_orders,
    COUNT(DISTINCT c.customer_unique_id) AS unique_customers,
    COUNT(oi.order_item_id) AS total_items_sold,
    ROUND(SUM(oi.price), 2) AS total_gmv_brl,
    ROUND(SUM(oi.freight_value), 2) AS total_freight_brl,
    ROUND(SUM(oi.price) / NULLIF(COUNT(DISTINCT o.order_id), 0), 2) AS aov_brl
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered';

-- Q2: Monthly GMV, Orders, MoM Growth %, and Running Total
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS year_month_str,
        COUNT(DISTINCT o.order_id) AS delivered_orders,
        ROUND(SUM(oi.price), 2) AS monthly_gmv
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
)
SELECT
    year_month_str,
    delivered_orders,
    monthly_gmv,
    LAG(monthly_gmv) OVER (ORDER BY year_month_str) AS prev_month_gmv,
    ROUND(
        (monthly_gmv - LAG(monthly_gmv) OVER (ORDER BY year_month_str)) * 100.0
        / NULLIF(LAG(monthly_gmv) OVER (ORDER BY year_month_str), 0),
        2
    ) AS mom_growth_pct,
    ROUND(SUM(monthly_gmv) OVER (ORDER BY year_month_str), 2) AS cumulative_gmv
FROM monthly_sales
ORDER BY year_month_str;

-- Q3: Order Status Distribution
SELECT
    order_status,
    COUNT(*) AS order_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS pct_of_orders
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;

-- Q4: Sales by Day of Week and Hour of Day
SELECT
    DAYNAME(o.order_purchase_timestamp) AS day_of_week,
    HOUR(o.order_purchase_timestamp) AS hour_of_day,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(SUM(oi.price), 2) AS gmv_brl
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY DAYOFWEEK(o.order_purchase_timestamp), DAYNAME(o.order_purchase_timestamp), HOUR(o.order_purchase_timestamp)
ORDER BY DAYOFWEEK(o.order_purchase_timestamp), hour_of_day;
