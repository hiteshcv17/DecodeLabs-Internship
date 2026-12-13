-- Phase 4: Grouping and Aggregate Analysis
-- Database: database/decodelabs.db (table: orders)
-- Safeguards:
--   * COUNT(*) counts all rows; COUNT(column) ignores NULLs.
--   * TotalPrice reflects recorded gross order value (Quantity * UnitPrice),
--     not realized revenue, because Cancelled/Returned/Pending orders are included.
--   * Sensitive identifiers (customer_id, shipping_address, tracking_number)
--     are not exposed in outputs.

-- ============================================================================
-- 1. ORDER ANALYSIS
-- ============================================================================

-- A1: Overall dataset summary (rows, distinct orders, distinct customers, coupon coverage)
-- Purpose: Verify total record count vs distinct order/customer counts and NULL behavior.
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    COUNT(DISTINCT o.customer_id) AS distinct_customers,
    COUNT(o.coupon_code) AS orders_with_coupon,
    COUNT(*) - COUNT(o.coupon_code) AS orders_without_coupon,
    ROUND(SUM(o.total_price), 2) AS recorded_gross_total,
    ROUND(AVG(o.total_price), 2) AS avg_recorded_order_value,
    MIN(o.total_price) AS min_order_value,
    MAX(o.total_price) AS max_order_value
FROM orders AS o;

-- A2: Order counts and recorded TotalPrice breakdown by OrderStatus
-- Purpose: Separate fulfilled (Delivered/Shipped) from Pending/Cancelled/Returned orders.
SELECT
    o.order_status,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS pct_of_orders,
    SUM(o.quantity) AS total_units,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_total_price,
    MIN(o.total_price) AS min_total_price,
    MAX(o.total_price) AS max_total_price
FROM orders AS o
GROUP BY o.order_status
ORDER BY recorded_total_price DESC;

-- ============================================================================
-- 2. PRODUCT ANALYSIS
-- ============================================================================

-- A3: Product performance ranked by recorded TotalPrice (all order statuses)
-- Purpose: Compare unit volume, recorded gross value, and price range across products.
SELECT
    o.product,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_quantity,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_total_price,
    ROUND(AVG(o.unit_price), 2) AS avg_unit_price,
    MIN(o.total_price) AS min_total_price,
    MAX(o.total_price) AS max_total_price
FROM orders AS o
GROUP BY o.product
ORDER BY recorded_total_price DESC;

-- A4: Products exceeding 500 total units sold (HAVING demonstration)
-- Purpose: Filter product aggregates using HAVING on total quantity.
SELECT
    o.product,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_quantity,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price
FROM orders AS o
GROUP BY o.product
HAVING SUM(o.quantity) > 500
ORDER BY total_quantity DESC;

-- ============================================================================
-- 3. PAYMENT ANALYSIS
-- ============================================================================

-- A5: Order counts and recorded TotalPrice by PaymentMethod
-- Purpose: Evaluate transaction volume and order value distribution across payment methods.
SELECT
    o.payment_method,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS pct_of_orders,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_total_price,
    MIN(o.total_price) AS min_total_price,
    MAX(o.total_price) AS max_total_price
FROM orders AS o
GROUP BY o.payment_method
ORDER BY order_count DESC;

-- ============================================================================
-- 4. CUSTOMER ANALYSIS (PRIVACY-PRESERVING)
-- ============================================================================

-- A6: Repeat-customer summary using GROUP BY + HAVING (no customer_id exposed)
-- Purpose: Quantify how many customers placed more than 1 order without exposing IDs.
SELECT
    COUNT(*) AS repeat_customer_count,
    SUM(c.order_count) AS total_orders_from_repeat_customers,
    MIN(c.order_count) AS min_orders_per_repeat_customer,
    MAX(c.order_count) AS max_orders_per_repeat_customer,
    ROUND(SUM(c.customer_total_price), 2) AS recorded_total_from_repeat_customers
FROM (
    SELECT
        o.customer_id,
        COUNT(*) AS order_count,
        SUM(o.total_price) AS customer_total_price
    FROM orders AS o
    GROUP BY o.customer_id
    HAVING COUNT(*) > 1
) AS c;

-- ============================================================================
-- 5. MARKETING ANALYSIS
-- ============================================================================

-- A7: Orders and coupon usage grouped by ReferralSource
-- Purpose: Compare acquisition channels by order volume, recorded value, and coupon usage.
SELECT
    o.referral_source,
    COUNT(*) AS order_count,
    COUNT(o.coupon_code) AS orders_with_coupon,
    COUNT(*) - COUNT(o.coupon_code) AS orders_without_coupon,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_total_price
FROM orders AS o
GROUP BY o.referral_source
ORDER BY recorded_total_price DESC;

-- A8: CouponCode usage breakdown (preserving SQL NULL as its own group)
-- Purpose: Demonstrate COUNT(*) vs COUNT(coupon_code) and compare order values by coupon.
SELECT
    COALESCE(o.coupon_code, 'NO_COUPON (NULL)') AS coupon_group,
    COUNT(*) AS order_count,
    COUNT(o.coupon_code) AS non_null_coupon_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS pct_of_orders,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_total_price,
    ROUND(AVG(o.items_in_cart), 2) AS avg_items_in_cart
FROM orders AS o
GROUP BY o.coupon_code
ORDER BY order_count DESC;

-- ============================================================================
-- 6. DATE ANALYSIS
-- ============================================================================

-- A9: Monthly order counts and recorded TotalPrice totals (Year-Month)
-- Purpose: Track order volume and recorded gross value over time (2023-01 to 2025-06).
SELECT
    strftime('%Y', o.order_date) AS order_year,
    strftime('%Y-%m', o.order_date) AS order_month,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_units,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price,
    ROUND(AVG(o.total_price), 2) AS avg_total_price
FROM orders AS o
GROUP BY order_year, order_month
ORDER BY order_month ASC;

-- A10: High-volume months with at least 45 orders (HAVING demonstration)
-- Purpose: Identify peak ordering months across the 30-month span.
SELECT
    strftime('%Y-%m', o.order_date) AS order_month,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_units,
    ROUND(SUM(o.total_price), 2) AS recorded_total_price
FROM orders AS o
GROUP BY order_month
HAVING COUNT(*) >= 45
ORDER BY order_count DESC, recorded_total_price DESC;
