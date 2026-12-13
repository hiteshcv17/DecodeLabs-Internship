# SQL Data Analysis Report – DecodeLabs Project 3

## 1. Project Introduction
This project performs structured SQL data analysis on the supplied DecodeLabs e-commerce order workbook (`Dataset for Data Analytics.xlsx`). Using a minimal Python import step into SQLite, all analytical work is executed directly in SQL and verified against the database.

## 2. Project Objective
Design and validate a clean SQLite database from the source Excel workbook, then demonstrate foundational, aggregate, and advanced SQL analysis to extract verifiable business insights while preserving data integrity and privacy.

## 3. Dataset Description
- **Source**: `Dataset for Data Analytics.xlsx` (worksheet `Sheet1`, unmodified)
- **Dimensions**: `1,200` order records across `14` columns
- **Date Range**: `2023-01-01` through `2025-06-30` (`671` distinct dates, `30` months)
- **Granularity**: One row per unique `OrderID` (`1,200` distinct orders, `1,189` distinct customers)
- **Missing Values**: Only `CouponCode` contains missing values (`309` rows, `25.75%`), preserved as SQL `NULL`.

## 4. Database Design
A single-table schema (`orders` in `database/decodelabs.db`) was chosen because all `14` columns have a `1:1` relationship with `order_id` (`TEXT PRIMARY KEY`), with no repeating line items or separate entity tables.
- Identifiers (`order_id`, `customer_id`, `tracking_number`) are stored as `TEXT`.
- Dates (`order_date`) are normalized to ISO-8601 `YYYY-MM-DD` `TEXT`.
- Monetary fields (`unit_price`, `total_price`) are stored as `REAL` rounded to `2` decimal places to remove IEEE-754 float noise.
- Indexes are defined on `order_date`, `order_status`, and `product`.

## 5. Data Import and Validation
The idempotent script `import_to_sqlite.py` (`openpyxl` + built-in `sqlite3`) loads `Sheet1` into `database/decodelabs.db`. Post-import SQL validation (documented in `reports/database_validation.md`) confirmed:
- `1,200` source rows = `1,200` database rows (and `1,200` on re-run).
- `0` duplicate `order_id`s and `0` duplicate full rows.
- `309` SQL `NULL`s in `coupon_code` and `0` blank strings across all `14` columns.
- Exact sum parity: `SUM(quantity) = 3,535`, `ROUND(SUM(total_price), 2) = 1,264,761.96`, and `MAX(ABS(total_price - ROUND(quantity * unit_price, 2))) = 0.0`.

## 6. SQL Concepts Demonstrated
- **Basic Retrieval & Filtering** (`sql/02_basic_queries.sql`, `sql/03_filtering_sorting.sql`): `SELECT`, specific columns, `DISTINCT`, `WHERE`, comparison operators (`=`, `>`, `>=`), `AND`, `OR`, `NOT`, `IN`, `BETWEEN`, `IS NULL`, `IS NOT NULL`, `LIKE`, `ORDER BY`, `LIMIT`.
- **Grouping & Aggregation** (`sql/04_aggregations.sql`): `GROUP BY`, `COUNT(*)`, `COUNT(column)`, `SUM()`, `AVG()`, `MIN()`, `MAX()`, `HAVING`, `ORDER BY` on aggregates.
- **Advanced SQL** (`sql/05_advanced_analysis.sql`): CTEs (`WITH`), scalar/table subqueries, `CASE WHEN`, conditional aggregation, SQLite `strftime()` date functions, and exhaustive percentage-contribution calculations.

## 7. Analytical Questions
The `28` executed queries (`Q1`–`Q11`, `A1`–`A10`, `B1`–`B7`) address:
1. Catalog, payment, status, and coupon enumerations, plus `NULL` coupon inspection.
2. High-value, bulk, date-bounded, and promotional order filtering.
3. Order volume and recorded gross value by `order_status`, `product`, `payment_method`, `referral_source`, `coupon_code`, and `year-month`.
4. Product share of recorded `total_price` vs `Delivered` value, and products above per-product averages.
5. Repeat-customer (`HAVING COUNT(*) > 1`) vs single-order customer profiles (without exposing `customer_id`).
6. Quarterly order and value trends (`2023-Q1` to `2025-Q2`).

## 8. Important SQL Queries and Explanations
- **Status & Fulfillment Segmentation (`A2`, `B1`, `B3`)**: Uses `GROUP BY` and `SUM(CASE WHEN order_status = 'Delivered' THEN ...)` to separate realized `Delivered` value (`242,600.32`) from `Cancelled`/`Returned` (`519,673.91`) and `Pending`/`Shipped` (`502,487.73`).
- **NULL-Safe Coupon Analysis (`A8`, `B6`)**: Demonstrates `COUNT(*)` vs `COUNT(coupon_code)` (`309` vs `0` for the `NULL` group) and `COALESCE`/`CASE WHEN` grouping.
- **Privacy-Preserving Repeat-Customer CTE (`A6`, `B5`)**: Aggregates by `customer_id` inside a CTE/subquery to classify `Repeat` vs `Single-Order` segments without outputting raw `customer_id`s.
- **Quarterly Share (`B7`)**: Combines `strftime('%Y', order_date)` and month-to-quarter arithmetic with a `CROSS JOIN` grand-total CTE.

## 9. Verified Query Results
All `28` queries executed cleanly against `database/decodelabs.db` (`28` passed, `0` failed) and exported non-sensitive CSV outputs to `outputs/query_results/` (`28` CSV files). All exhaustive percentage-contribution tables sum to `99.99%`–`100.01%` (within 2-decimal rounding), and all full-partition groupings reconcile to `1,200` orders and `1,264,761.96` recorded `total_price`.

## 10. Key Findings
1. **Fulfillment split**: Only `19.25%` (`231` orders, `242,600.32`) are `Delivered`, while `41.42%` (`497` orders, `519,673.91`) are `Cancelled` or `Returned`.
2. **Product leaders**: `Chair` (`15.47%`) and `Printer` (`15.47%`) lead gross recorded value, whereas `Laptop` (`40,714.43`) and `Phone` (`40,345.41`) lead `Delivered` value.
3. **Channels & payments**: `Instagram` leads order share (`21.58%`), `Email` has the highest `Delivered` rate (`24.00%`), and `Credit Card` has the highest average order value (`1,127.55`).
4. **Customers**: `1,189` distinct customers; `11` repeat customers placed `2` orders each (`22` orders total).
5. **Coupons**: `74.25%` of orders use a coupon (`FREESHIP`, `WINTER15`, `SAVE10`), `25.75%` are `NULL`, and `total_price` is strictly `quantity * unit_price`.
6. **Time trend**: `2024-Q2` is the peak quarter (`137` orders, `145,590.79`); `2025-Q1` is the lowest (`113` orders, `103,617.61`).

*(See `reports/findings.md` for full query-by-query details and limitations.)*

## 11. Limitations and Assumptions
- **Pre-discount pricing**: `total_price` equals `quantity * unit_price` on every row; coupon discounts are not subtracted.
- **No cost/margin data**: Product profitability cannot be determined.
- **Incomplete 2025**: Data ends `2025-06-30`, covering only `Q1`–`Q2` of `2025`.
- **Observational scope**: Differences across channels, payment methods, or coupons are descriptive associations, not causal effects.
- **Privacy**: `shipping_address`, `tracking_number`, and `customer_id` are excluded from all exported reports and CSVs.

## 12. Conclusion
The DecodeLabs Project 3 SQLite database and SQL analytical suite are fully validated, reproducible, and free of unresolved errors. All `28` queries execute cleanly against `database/decodelabs.db` and reconcile to the unmodified source workbook.
