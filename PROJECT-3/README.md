# DecodeLabs Data Analytics – Project 3 (SQL Analysis)

## Project Overview
Structured SQL data analysis of the supplied DecodeLabs e-commerce order dataset (`Dataset for Data Analytics.xlsx`), imported into a validated SQLite database (`database/decodelabs.db`) and analyzed using `28` reproducible SQL queries.

## Objectives
- Import the unmodified Excel workbook into a clean, single-table SQLite database without losing or altering records.
- Demonstrate foundational, aggregate, and advanced SQL techniques directly against SQLite.
- Verify every query and reconcile all totals while excluding sensitive personal/operational fields from reports.

## Tools & Technologies
- **SQLite** (`3.50.4` via Python built-in `sqlite3`)
- **Python** (`3.14.3` — used only for Excel-to-SQLite import)
- **openpyxl** (`3.1.5` — read-only Excel ingestion)

## Dataset Description
- **Source**: `Dataset for Data Analytics.xlsx` (`Sheet1`, `1,200` data rows, `14` columns)
- **Date Range**: `2023-01-01` to `2025-06-30` (`30` months)
- **Granularity**: `1` row per unique `OrderID` (`1,200` orders, `1,189` distinct customers)
- **Missing Values**: `309` missing `CouponCode` values preserved as SQL `NULL`

## Project Structure
```text
DecodeLabs_Data_Analytics_Project_3/
├── Dataset for Data Analytics.xlsx   # Original source workbook (unmodified)
├── import_to_sqlite.py               # Minimal, idempotent Excel-to-SQLite importer
├── requirements.txt                  # Python dependency (openpyxl)
├── README.md                         # Project documentation
├── database/
│   └── decodelabs.db                 # SQLite database (table: orders)
├── sql/
│   ├── 02_basic_queries.sql          # Basic retrieval, DISTINCT, IS NULL (Q1–Q6)
│   ├── 03_filtering_sorting.sql      # Filtering, logical ops, ranges, LIKE (Q7–Q11)
│   ├── 04_aggregations.sql           # GROUP BY, aggregates, HAVING (A1–A10)
│   └── 05_advanced_analysis.sql      # CTEs, subqueries, CASE WHEN, % share (B1–B7)
├── outputs/
│   └── query_results/                # 28 verified CSV exports (no sensitive fields)
└── reports/
    ├── database_validation.md        # Post-import SQL validation report
    ├── findings.md                   # Query-referenced analytical findings
    └── sql_analysis_report.md        # Full technical & analytical report
```

## Database Setup
1. Install the single dependency:
   ```powershell
   pip install -r requirements.txt
   ```
2. Run the idempotent import script:
   ```powershell
   python import_to_sqlite.py
   ```
   This creates `database/decodelabs.db` with `1,200` rows in `orders` (re-running recreates the table cleanly without duplicating records).

## Executing SQL Scripts
Run any `.sql` file against `database/decodelabs.db` using `sqlite3` CLI or Python's built-in `sqlite3` module:
```powershell
python -c "import sqlite3; conn=sqlite3.connect('database/decodelabs.db'); print(conn.execute('SELECT COUNT(*) FROM orders').fetchone())"
```

## Main Analytical Areas
1. **Order & Fulfillment Status** (`Delivered` vs `Shipped`, `Pending`, `Cancelled`, `Returned`)
2. **Product Performance** (unit volume, gross recorded `total_price`, `Delivered` value)
3. **Payment & Order-Value Tiers** (`Online`, `Cash`, `Credit Card`, `Debit Card`, `Gift Card`)
4. **Customer Repeat Behavior** (privacy-preserving repeat-customer segmentation)
5. **Marketing & Coupons** (`ReferralSource` share, `CouponCode` usage including `NULL`)
6. **Temporal Trends** (monthly and quarterly volume and recorded value)

## Key Results & Limitations
- **Results**: `1,200` orders total `1,264,761.96` in recorded gross value, but only `231` orders (`19.25%`, `242,600.32`) are `Delivered`, while `497` (`41.42%`) are `Cancelled` or `Returned`. `Chair` and `Printer` lead gross value (`15.47%` each), while `Laptop` (`40,714.43`) leads `Delivered` value.
- **Limitations**: `total_price` equals `quantity * unit_price` (coupon discounts are not deducted), cost/margin data is absent, `2025` covers only `Jan`–`Jun`, and all comparisons are observational (non-causal).
