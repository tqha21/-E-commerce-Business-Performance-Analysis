-- ============================================================================
-- 01_create_database.sql
-- Purpose: Initialize the ecommerce_analytics database and dedicated ETL user.
-- Note: Run this script once with an admin account in MySQL Workbench.
--       Replace 'CHANGE_THIS_STRONG_PASSWORD' before running.
-- ============================================================================

CREATE DATABASE IF NOT EXISTS ecommerce_analytics
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- Create a dedicated non-root user for the Python ETL pipeline and Power BI
CREATE USER IF NOT EXISTS 'da_etl_user'@'localhost'
    IDENTIFIED BY 'CHANGE_THIS_STRONG_PASSWORD';

GRANT ALL PRIVILEGES ON ecommerce_analytics.* TO 'da_etl_user'@'localhost';
FLUSH PRIVILEGES;

USE ecommerce_analytics;
SELECT DATABASE() AS active_database;
