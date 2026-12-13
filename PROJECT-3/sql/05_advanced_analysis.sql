-- Phase 5: Advanced SQL Analysis and Business Questions
-- Database: database/decodelabs.db (table: orders)
-- Safeguards:
--   * Percentage contributions use identical numerator/denominator populations
--     and are checked to sum to ~100.00% across exhaustive partitions.
--   * No causal claims are inferred from observational comparisons.
--   * Sensitive fields (customer_id, shipping_address, tracking_number)
--     are not exposed in outputs.

-- ============================================================================
-- B1: Product Contribution to Recorded TotalPrice & Fulfillment Breakdown
-- ============================================================================
-- Question: Which products contribute the largest share of recorded TotalPrice,
--           and how much of each product's value is Delivered vs Cancelled/Returned?
-- Techniques: CTE, Conditional Aggregation (CASE WHEN), Percentage Contribution
WITH overall AS (
    SELECT
        SUM(o.total_price) AS grand_total_price,
        SUM(o.quantity) AS grand_total_qty
    FROM orders AS o
)
SELECT
    o.product,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_quantity,
    ROUND(100.0 * SUM(o.quantity) / ov.grand_total_qty, 2) AS pct_of_total_quantity,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(100.0 * SUM(o.total_price) / ov.grand_total_price, 2) AS pct_of_recorded_total,
    ROUND(SUM(CASE WHEN o.order_status = 'Delivered' THEN o.total_price ELSE 0 END), 2) AS delivered_total_price,
    ROUND(SUM(CASE WHEN o.order_status IN ('Cancelled', 'Returned') THEN o.total_price ELSE 0 END), 2) AS cancelled_or_returned_value
FROM orders AS o
CROSS JOIN overall AS ov
GROUP BY o.product, ov.grand_total_price, ov.grand_total_qty
ORDER BY recorded_total_price DESC;

-- ============================================================================
-- B2: Products Above the Overall Product-Level Average Quantity or Order Value
-- ============================================================================
-- Question: Which products exceed the overall per-product average quantity (3,535 / 7 = 505.0)
--           or average recorded TotalPrice (1,264,761.96 / 7 = 180,680.28)?
-- Techniques: Subquery, GROUP BY, HAVING
SELECT
    o.product,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_quantity,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_order_value
FROM orders AS o
GROUP BY o.product
HAVING SUM(o.quantity) > (
    SELECT AVG(p.prod_qty)
    FROM (
        SELECT SUM(quantity) AS prod_qty
        FROM orders
        GROUP BY product
    ) AS p
)
OR SUM(o.total_price) > (
    SELECT AVG(p.prod_total)
    FROM (
        SELECT SUM(total_price) AS prod_total
        FROM orders
        GROUP BY product
    ) AS p
)
ORDER BY recorded_total_price DESC;

-- ============================================================================
-- B3: Referral Source Order Share & Fulfillment Breakdown
-- ============================================================================
-- Question: Which referral sources account for the highest proportion of orders,
--           and how do their Delivered and Cancelled/Returned rates compare?
-- Techniques: CTE, Conditional Aggregation, Percentage Contribution
WITH totals AS (
    SELECT COUNT(*) AS total_orders
    FROM orders
)
SELECT
    o.referral_source,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / t.total_orders, 2) AS pct_of_orders,
    SUM(CASE WHEN o.order_status = 'Delivered' THEN 1 ELSE 0 END) AS delivered_orders,
    ROUND(100.0 * SUM(CASE WHEN o.order_status = 'Delivered' THEN 1 ELSE 0 END) / COUNT(*), 2) AS delivered_rate_pct,
    SUM(CASE WHEN o.order_status IN ('Cancelled', 'Returned') THEN 1 ELSE 0 END) AS cancelled_or_returned_orders,
    ROUND(100.0 * SUM(CASE WHEN o.order_status IN ('Cancelled', 'Returned') THEN 1 ELSE 0 END) / COUNT(*), 2) AS cancel_return_rate_pct,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price
FROM orders AS o
CROSS JOIN totals AS t
GROUP BY o.referral_source, t.total_orders
ORDER BY order_count DESC;

-- ============================================================================
-- B4: Payment Method Average Value & Order-Size Tier Distribution
-- ============================================================================
-- Question: Which payment methods have the highest average recorded TotalPrice,
--           and how do orders distribute across Low (<500), Medium (500-1499.99),
--           and High (>=1500) order-value tiers (bracketing dataset mean 1,053.97)?
-- Techniques: CASE WHEN, Conditional Aggregation, ORDER BY
SELECT
    o.payment_method,
    COUNT(*) AS order_count,
    ROUND(AVG(o.total_price), 2) AS avg_recorded_total_price,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    SUM(CASE WHEN o.total_price < 500 THEN 1 ELSE 0 END) AS low_tier_lt_500,
    SUM(CASE WHEN o.total_price >= 500 AND o.total_price < 1500 THEN 1 ELSE 0 END) AS mid_tier_500_to_1499,
    SUM(CASE WHEN o.total_price >= 1500 THEN 1 ELSE 0 END) AS high_tier_ge_1500
FROM orders AS o
GROUP BY o.payment_method
ORDER BY avg_recorded_total_price DESC;

-- ============================================================================
-- B5: Repeat-Customer vs Single-Order Customer Profile (Privacy-Preserving)
-- ============================================================================
-- Question: How do customers with multiple orders (HAVING COUNT(*) > 1) compare
--           to single-order customers in order value, coupon usage, and delivery rate?
-- Techniques: CTE, Subquery/Grouping, CASE WHEN, Conditional Aggregation
WITH customer_counts AS (
    SELECT
        o.customer_id,
        COUNT(*) AS orders_per_customer
    FROM orders AS o
    GROUP BY o.customer_id
)
SELECT
    CASE
        WHEN cc.orders_per_customer > 1 THEN 'Repeat Customer (2+ orders)'
        ELSE 'Single-Order Customer (1 order)'
    END AS customer_segment,
    COUNT(DISTINCT o.customer_id) AS distinct_customers,
    COUNT(*) AS total_orders,
    ROUND(AVG(o.total_price), 2) AS avg_recorded_total_price,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    SUM(CASE WHEN o.coupon_code IS NOT NULL THEN 1 ELSE 0 END) AS orders_with_coupon,
    ROUND(100.0 * SUM(CASE WHEN o.coupon_code IS NOT NULL THEN 1 ELSE 0 END) / COUNT(*), 2) AS coupon_usage_pct,
    SUM(CASE WHEN o.order_status = 'Delivered' THEN 1 ELSE 0 END) AS delivered_orders
FROM orders AS o
INNER JOIN customer_counts AS cc
    ON o.customer_id = cc.customer_id
GROUP BY customer_segment
ORDER BY total_orders DESC;

-- ============================================================================
-- B6: Coupon Presence vs Missing Coupon (NULL) Comparison
-- ============================================================================
-- Question: How do orders with a recorded coupon compare to orders with NULL coupon_code
--           in order share, cart size, and fulfillment status?
-- Techniques: CTE, CASE WHEN, IS NULL, Percentage Contribution
WITH totals AS (
    SELECT COUNT(*) AS total_orders
    FROM orders
)
SELECT
    CASE
        WHEN o.coupon_code IS NULL THEN 'No Coupon (NULL)'
        ELSE o.coupon_code
    END AS coupon_category,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / t.total_orders, 2) AS pct_of_orders,
    ROUND(AVG(o.items_in_cart), 2) AS avg_items_in_cart,
    ROUND(AVG(o.total_price), 2) AS avg_recorded_total_price,
    ROUND(100.0 * SUM(CASE WHEN o.order_status = 'Delivered' THEN 1 ELSE 0 END) / COUNT(*), 2) AS delivered_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN o.order_status IN ('Cancelled', 'Returned') THEN 1 ELSE 0 END) / COUNT(*), 2) AS cancel_return_rate_pct
FROM orders AS o
CROSS JOIN totals AS t
GROUP BY coupon_category, t.total_orders
ORDER BY order_count DESC;

-- ============================================================================
-- B7: Quarterly Trend & Share of 30-Month Recorded TotalPrice
-- ============================================================================
-- Question: How do order volume, gross recorded TotalPrice, and Delivered TotalPrice
--           vary across calendar quarters (2023-Q1 through 2025-Q2)?
-- Techniques: CTE, SQLite Date Functions (strftime), Conditional Aggregation, Percentage Contribution
WITH overall AS (
    SELECT
        COUNT(*) AS grand_total_orders,
        SUM(o.total_price) AS grand_total_price
    FROM orders AS o
)
SELECT
    strftime('%Y', o.order_date) || '-Q' ||
        CAST(((CAST(strftime('%m', o.order_date) AS INTEGER) + 2) / 3) AS TEXT) AS year_quarter,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / ov.grand_total_orders, 2) AS pct_of_orders,
    SUM(o.quantity) AS total_units,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(100.0 * SUM(o.total_price) / ov.grand_total_price, 2) AS pct_of_recorded_total,
    ROUND(SUM(CASE WHEN o.order_status = 'Delivered' THEN o.total_price ELSE 0 END), 2) AS delivered_total_price
FROM orders AS o
CROSS JOIN overall AS ov
GROUP BY year_quarter, ov.grand_total_orders, ov.grand_total_price
ORDER BY year_quarter ASC;
