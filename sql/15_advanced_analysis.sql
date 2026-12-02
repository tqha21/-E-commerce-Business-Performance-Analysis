-- ============================================================================
-- 15_advanced_analysis.sql
-- Purpose: Advanced SQL Analytics (Rolling 3-Month GMV, Seller Pareto,
--          Category MoM Growth, Multi-seller Order Attribution Check)
-- ============================================================================
USE ecommerce_analytics;

-- A1: 3-Month Rolling Average GMV
WITH monthly_gmv AS (
    SELECT
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS ym,
        ROUND(SUM(oi.price), 2) AS gmv
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
)
SELECT
    ym,
    gmv,
    ROUND(
        AVG(gmv) OVER (ORDER BY ym ROWS BETWEEN 2 PRECEDING AND CURRENT ROW),
        2
    ) AS rolling_3m_avg_gmv
FROM monthly_gmv
ORDER BY ym;

-- A2: Seller Revenue Concentration (Top Decile Share via NTILE)
WITH seller_gmv AS (
    SELECT
        oi.seller_id,
        ROUND(SUM(oi.price), 2) AS gmv
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY oi.seller_id
),
ranked_sellers AS (
    SELECT
        seller_id,
        gmv,
        NTILE(10) OVER (ORDER BY gmv DESC) AS decile
    FROM seller_gmv
)
SELECT
    decile,
    COUNT(*) AS seller_count,
    ROUND(SUM(gmv), 2) AS decile_gmv,
    ROUND(SUM(gmv) * 100.0 / SUM(SUM(gmv)) OVER (), 2) AS gmv_share_pct
FROM ranked_sellers
GROUP BY decile
ORDER BY decile;

-- A3: Check Multi-Seller Orders (Limitation for Order-Level Review Attribution)
SELECT
    seller_count_per_order,
    COUNT(*) AS order_count
FROM (
    SELECT order_id, COUNT(DISTINCT seller_id) AS seller_count_per_order
    FROM order_items
    GROUP BY order_id
) t
GROUP BY seller_count_per_order
ORDER BY seller_count_per_order;
