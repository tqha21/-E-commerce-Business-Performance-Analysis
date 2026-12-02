-- ============================================================================
-- 14_rfm_analysis.sql
-- Purpose: Customer RFM Segmentation & Cohort Retention Matrix
-- ============================================================================
USE ecommerce_analytics;

-- Q16: RFM Segmentation (Delivered Orders, customer_unique_id grain)
WITH ref_date AS (
    SELECT DATE_ADD(DATE(MAX(order_purchase_timestamp)), INTERVAL 1 DAY) AS ref_dt
    FROM orders
    WHERE order_status = 'delivered'
),
rfm_base AS (
    SELECT
        c.customer_unique_id,
        DATEDIFF((SELECT ref_dt FROM ref_date), DATE(MAX(o.order_purchase_timestamp))) AS recency_days,
        COUNT(DISTINCT o.order_id) AS frequency,
        ROUND(SUM(oi.price), 2) AS monetary
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
),
rfm_scores AS (
    SELECT
        customer_unique_id,
        recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        CASE
            WHEN frequency = 1 THEN 1
            WHEN frequency = 2 THEN 3
            WHEN frequency = 3 THEN 4
            ELSE 5
        END AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM rfm_base
)
SELECT
    CASE
        WHEN r_score >= 4 AND f_score >= 3 AND m_score >= 4 THEN 'Champions'
        WHEN f_score >= 3 AND m_score >= 3 THEN 'Loyal Customers'
        WHEN r_score >= 4 AND f_score = 1 THEN 'New / Recent Customers'
        WHEN r_score <= 2 AND m_score >= 4 THEN 'At Risk (High Value)'
        WHEN r_score <= 2 THEN 'Hibernating / Lost'
        ELSE 'Potential / Regular'
    END AS customer_segment,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS customer_share_pct,
    ROUND(SUM(monetary), 2) AS total_gmv_brl,
    ROUND(AVG(monetary), 2) AS avg_monetary_brl
FROM rfm_scores
GROUP BY customer_segment
ORDER BY total_gmv_brl DESC;

-- Q17: Monthly Cohort Retention Analysis
WITH customer_cohort AS (
    SELECT
        c.customer_unique_id,
        DATE_FORMAT(MIN(o.order_purchase_timestamp), '%Y-%m-01') AS cohort_month
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
),
order_months AS (
    SELECT DISTINCT
        c.customer_unique_id,
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m-01') AS order_month
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
),
cohort_activity AS (
    SELECT
        cc.cohort_month,
        TIMESTAMPDIFF(MONTH, STR_TO_DATE(cc.cohort_month, '%Y-%m-%d'), STR_TO_DATE(om.order_month, '%Y-%m-%d')) AS cohort_index,
        COUNT(DISTINCT cc.customer_unique_id) AS active_customers
    FROM customer_cohort cc
    JOIN order_months om ON cc.customer_unique_id = om.customer_unique_id
    GROUP BY cc.cohort_month, cohort_index
)
SELECT
    cohort_month,
    cohort_index,
    active_customers,
    FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY cohort_index) AS cohort_size,
    ROUND(
        active_customers * 100.0 / FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY cohort_index),
        2
    ) AS retention_rate_pct
FROM cohort_activity
ORDER BY cohort_month, cohort_index;
