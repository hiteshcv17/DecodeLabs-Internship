-- Phase 3: Filtering, Logical Operators, Ranges, Pattern Matching, and Sorting
-- Database: database/decodelabs.db (table: orders)
-- Note: Sensitive fields (shipping_address, tracking_number, customer_id)
--       are intentionally excluded from query outputs.

-- Q7: Which delivered orders have a total_price of at least 2,500?
-- Purpose: Identify high-value completed (Delivered) transactions above threshold.
-- Concepts: WHERE, comparison operators (=, >=), AND, ORDER BY
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.quantity,
    o.unit_price,
    o.total_price,
    o.payment_method
FROM orders AS o
WHERE o.order_status = 'Delivered'
  AND o.total_price >= 2500
ORDER BY o.total_price DESC, o.order_date ASC;

-- Q8: Which high-quantity orders (quantity >= 4) used card/online payment
--     and were NOT cancelled or returned?
-- Purpose: Retrieve active/fulfilled bulk orders paid via digital/card methods.
-- Concepts: IN, NOT, AND, comparison operator (>=), ORDER BY, LIMIT
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.quantity,
    o.total_price,
    o.payment_method,
    o.order_status
FROM orders AS o
WHERE o.quantity >= 4
  AND o.payment_method IN ('Credit Card', 'Debit Card', 'Online')
  AND NOT (o.order_status IN ('Cancelled', 'Returned'))
ORDER BY o.quantity DESC, o.total_price DESC
LIMIT 20;

-- Q9: Which orders in Q1 2025 (2025-01-01 to 2025-03-31) were Cancelled or Returned?
-- Purpose: Inspect Q1 2025 non-fulfilled orders within a defined date range.
-- Concepts: BETWEEN, AND, OR, ORDER BY, LIMIT
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.quantity,
    o.total_price,
    o.order_status,
    o.referral_source
FROM orders AS o
WHERE o.order_date BETWEEN '2025-01-01' AND '2025-03-31'
  AND (o.order_status = 'Cancelled' OR o.order_status = 'Returned')
ORDER BY o.order_date ASC, o.order_id ASC
LIMIT 20;

-- Q10: Which orders used a coupon code starting with 'WINTER' or 'SAVE'
--      and had more than 5 items in cart?
-- Purpose: Examine promotional orders with larger cart sizes using pattern matching.
-- Concepts: LIKE, OR, AND, comparison operator (>), ORDER BY, LIMIT
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.items_in_cart,
    o.coupon_code,
    o.total_price,
    o.order_status
FROM orders AS o
WHERE (o.coupon_code LIKE 'WINTER%' OR o.coupon_code LIKE 'SAVE%')
  AND o.items_in_cart > 5
ORDER BY o.items_in_cart DESC, o.total_price DESC
LIMIT 20;

-- Q11: What are the top 10 highest-value Delivered orders overall?
-- Purpose: Rank the largest completed orders by total_price.
-- Concepts: WHERE, ORDER BY, LIMIT
SELECT
    o.order_id,
    o.order_date,
    o.product,
    o.quantity,
    o.unit_price,
    o.total_price,
    o.coupon_code,
    o.referral_source
FROM orders AS o
WHERE o.order_status = 'Delivered'
ORDER BY o.total_price DESC, o.order_date DESC
LIMIT 10;
