-- ============================================================================
-- 08_product_analysis.sql
-- Purpose: Category Performance, Pareto (80/20) & ABC Classification
-- ============================================================================
USE ecommerce_analytics;

-- Q5: Top 10 Categories by GMV and Items Sold
SELECT
    p.product_category_name_english AS category,
    COUNT(oi.order_item_id) AS items_sold,
    COUNT(DISTINCT oi.order_id) AS order_count,
    ROUND(SUM(oi.price), 2) AS gmv_brl,
    ROUND(AVG(oi.price), 2) AS avg_item_price
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.order_status = 'delivered'
GROUP BY p.product_category_name_english
ORDER BY gmv_brl DESC
LIMIT 10;

-- Q6: Pareto & ABC Analysis by Product Category
WITH category_gmv AS (
    SELECT
        p.product_category_name_english AS category,
        ROUND(SUM(oi.price), 2) AS gmv_brl
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE o.order_status = 'delivered'
    GROUP BY p.product_category_name_english
),
pareto AS (
    SELECT
        category,
        gmv_brl,
        ROUND(gmv_brl * 100.0 / SUM(gmv_brl) OVER (), 2) AS gmv_share_pct,
        ROUND(
            SUM(gmv_brl) OVER (ORDER BY gmv_brl DESC) * 100.0 / SUM(gmv_brl) OVER (),
            2
        ) AS cumulative_gmv_pct
    FROM category_gmv
)
SELECT
    category,
    gmv_brl,
    gmv_share_pct,
    cumulative_gmv_pct,
    CASE
        WHEN cumulative_gmv_pct <= 80.0 THEN 'A (Core 80%)'
        WHEN cumulative_gmv_pct <= 95.0 THEN 'B (Next 15%)'
        ELSE 'C (Long Tail 5%)'
    END AS abc_tier
FROM pareto
ORDER BY gmv_brl DESC;
