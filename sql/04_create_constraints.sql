-- ============================================================================
-- 04_create_constraints.sql
-- Purpose: Verify and enforce referential integrity & check constraints.
-- Note: Core constraints are defined in 03_create_core_tables.sql; this script
--       verifies active constraints in information_schema.
-- ============================================================================
USE ecommerce_analytics;

SELECT
    TABLE_NAME,
    CONSTRAINT_NAME,
    CONSTRAINT_TYPE
FROM information_schema.TABLE_CONSTRAINTS
WHERE TABLE_SCHEMA = 'ecommerce_analytics'
ORDER BY TABLE_NAME, CONSTRAINT_TYPE;
