-- Phase 3: Basic SQL Queries and Data Retrieval
-- Database: database/decodelabs.db (table: orders)
-- Note: Sensitive fields (shipping_address, tracking_number, customer_id)
--       are intentionally excluded from query outputs.

-- Q1: What do the earliest 10 recorded orders look like?
-- Purpose: Inspect core order attributes while excluding sensitive identifiers.
-- Concepts: SELECT (specific columns), ORDER BY, LIMIT
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.quantity,
    o.unit_price,
    o.total_price,
    o.payment_method,
    o.order_status
FROM orders AS o
ORDER BY o.order_date ASC, o.order_id ASC
LIMIT 10;

-- Q2: What distinct products are sold in the dataset?
-- Purpose: Identify the complete product catalog present in orders.
-- Concepts: SELECT DISTINCT, ORDER BY
SELECT DISTINCT
    o.product
FROM orders AS o
ORDER BY o.product ASC;

-- Q3: What distinct payment methods are used across orders?
-- Purpose: Enumerate all payment channels recorded in the dataset.
-- Concepts: SELECT DISTINCT, ORDER BY
SELECT DISTINCT
    o.payment_method
FROM orders AS o
ORDER BY o.payment_method ASC;

-- Q4: What distinct order statuses exist?
-- Purpose: Identify all lifecycle states used to track order fulfillment.
-- Concepts: SELECT DISTINCT, ORDER BY
SELECT DISTINCT
    o.order_status
FROM orders AS o
ORDER BY o.order_status ASC;

-- Q5: Which 15 most recent orders were placed without a coupon code?
-- Purpose: Verify SQL NULL handling for missing coupon_code values.
-- Concepts: WHERE, IS NULL, ORDER BY, LIMIT
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.quantity,
    o.total_price,
    o.order_status,
    o.coupon_code
FROM orders AS o
WHERE o.coupon_code IS NULL
ORDER BY o.order_date DESC, o.order_id DESC
LIMIT 15;

-- Q6: What distinct coupon codes are recorded when a coupon is applied?
-- Purpose: List all non-null promotional codes used by customers.
-- Concepts: SELECT DISTINCT, WHERE, IS NOT NULL, ORDER BY
SELECT DISTINCT
    o.coupon_code
FROM orders AS o
WHERE o.coupon_code IS NOT NULL
ORDER BY o.coupon_code ASC;
