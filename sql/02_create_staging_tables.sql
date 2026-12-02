-- ============================================================================
-- 02_create_staging_tables.sql
-- Purpose: Staging tables mirror cleaned CSV structure for safe ingestion.
-- Note: src/load.py can also recreate stg_* tables automatically.
-- ============================================================================
USE ecommerce_analytics;

DROP TABLE IF EXISTS stg_orders;
CREATE TABLE stg_orders (
    order_id VARCHAR(64),
    customer_id VARCHAR(64),
    order_status VARCHAR(32),
    order_purchase_timestamp DATETIME,
    order_approved_at DATETIME NULL,
    order_delivered_carrier_date DATETIME NULL,
    order_delivered_customer_date DATETIME NULL,
    order_estimated_delivery_date DATETIME NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
