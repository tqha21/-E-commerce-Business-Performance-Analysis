-- ============================================================================
-- 13_review_analysis.sql
-- Purpose: Customer Satisfaction (Review Score Distribution & Late Impact)
-- ============================================================================
USE ecommerce_analytics;

-- Q14: Review Score Distribution
SELECT
    review_score,
    COUNT(*) AS review_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share_pct
FROM order_reviews
GROUP BY review_score
ORDER BY review_score DESC;

-- Q15: Review Score Comparison (On-time vs Late Delivery)
SELECT
    CASE
        WHEN DATE(o.order_delivered_customer_date) > DATE(o.order_estimated_delivery_date) THEN 'Late'
        ELSE 'On-time'
    END AS delivery_timeliness,
    COUNT(*) AS review_count,
    ROUND(AVG(r.review_score), 2) AS avg_review_score,
    ROUND(SUM(CASE WHEN r.review_score IN (1, 2) THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS negative_review_pct
FROM order_reviews r
JOIN orders o ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY delivery_timeliness;
