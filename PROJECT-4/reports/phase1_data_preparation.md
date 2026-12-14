# Phase 1 – Data Understanding and Preparation Report

## 1. Existing Assets & Preparation Summary
- **Inputs Inspected:** [Dataset for Data Analytics.xlsx](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/Dataset%20for%20Data%20Analytics.xlsx) (`Sheet1`, 1,200 rows × 14 columns) and [phase0_dataset_audit.md](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/reports/phase0_dataset_audit.md).
- **Preparation Script Created:** [prepare_data.py](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/src/prepare_data.py).
- **Prepared Dataset Created:** [orders_prepared.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/data/orders_prepared.csv) (1,200 rows × 17 columns).

---

## 2. Detailed Investigation Findings

### A. Data Types, Duplicates, and Mathematical Consistency
- **Date Parsing:** `Date` parses cleanly as `datetime64[us]` covering `2023-01-01` through `2025-06-30`.
- **Numeric Types:** `Quantity` (`int64`, `1–5`), `ItemsInCart` (`int64`, `1–10`), `UnitPrice` (`float64`, `11.39–699.93`), and `TotalPrice` (`float64`, `11.39–3,456.40`).
- **Duplicate `OrderID` Check:** **0 duplicate `OrderID`s** (`1,200` unique IDs across `1,200` rows) and **0 duplicate full rows**. Every row represents a distinct order; no deduplication is required.
- **`Quantity × UnitPrice = TotalPrice` Verification:** Exact match across all 1,200 rows (`max |TotalPrice - Quantity × UnitPrice| = 4.55e-13`).

### B. Investigation of Missing `CouponCode` Values (309 Rows / 25.75%)
Comparing `CouponCode` missing (`HasCoupon = False`, n = 309) against populated (`HasCoupon = True`, n = 891):
- **Yearly Consistency:** Missing rate is stable across all years — 2023 (`133/510` = `26.08%`), 2024 (`118/459` = `25.71%`), and 2025 H1 (`58/231` = `25.11%`).
- **Order Value & Quantity:** Mean `TotalPrice` is `1,043.37` (median `834.12`) without a coupon vs. `1,057.64` (median `819.50`) with a coupon; median `Quantity` is `3.0` in both groups.
- **Status & Payment Mix:** All 5 `OrderStatus` and 5 `PaymentMethod` categories appear in both groups without anomalous concentration.
- **Conclusion:** Missing `CouponCode` values are consistent with **orders placed without a promotional coupon**, not missing-data corruption. Per Phase 1 rules, `NaN` values were **preserved** in `CouponCode` pending your approval to label them `"No Coupon"` in visualizations.

### C. `OrderStatus` Categories
- Five nearly balanced categories: `Cancelled` (250), `Returned` (247), `Pending` (237), `Shipped` (235), and `Delivered` (231).
- No statuses were combined or treated as recognized revenue.

### D. Date Coverage for Time-Based Analysis
- All **30 consecutive months** (`2023-01` to `2025-06`) are populated.
- Monthly order counts range from **27** (`2025-01`) to **53** (`2024-06`), with a mean of **40.0** and median of **41.0** orders/month—sufficient for monthly and quarterly trend analysis.
- **Important Caveat:** `2025` includes only **H1 (Jan–Jun, 6 months, 231 orders)** compared to 12 full months in `2023` (510 orders) and `2024` (459 orders). Full-year comparisons must account for partial-year 2025 coverage.

### E. Outliers & Unusual Records
- `Quantity`, `UnitPrice`, and `ItemsInCart` have **0** IQR outliers.
- `TotalPrice` has **8** observations above the upper IQR fence (`3,330.41`), up to `3,456.40`. All 8 are valid `Quantity = 5` high-unit-price orders and are **retained**.

### F. Sensitive / Non-Visual Columns Excluded
- `CustomerID`, `ShippingAddress`, and `TrackingNumber` were excluded from `data/orders_prepared.csv` to prevent exposure of personal or operational identifiers in visualizations.

---

## 3. Non-Destructive Transformations Applied
Only additive, non-destructive columns were created (no rows removed, no original values overwritten, no ML encoding/scaling):
- `OrderYear` (integer year from `Date`)
- `OrderMonth` (integer month `1–12` from `Date`)
- `OrderYearMonth` (`YYYY-MM` string for chronological grouping)
- `OrderQuarter` (`YYYYQ#` string for quarterly grouping)
- `HasCoupon` (boolean `CouponCode.notna()`)
- `AdditionalCartItems` (`ItemsInCart - Quantity`)

---

## 4. Items Requiring Your Approval Before Phase 2

| Issue | Affected Records | Proposed Treatment | Possible Impact on Results |
|---|---:|---|---|
| Missing `CouponCode` (`NaN`) | 309 rows (`25.75%`) | Label as `"No Coupon"` in Phase 2/3 charts and tables (keep raw `NaN` in `CouponCode` or map only for display). | Makes non-coupon orders an explicit comparison category rather than dropping 25.75% of orders. |
| `OrderStatus` financial interpretation (`Cancelled`: 250, `Returned`: 247, `Pending`: 237, `Shipped`: 235, `Delivered`: 231) | 1,200 rows (`100%`) | Keep all 5 statuses separate; report `TotalPrice` as **recorded gross order value** and show status-segmented views alongside overall totals. | Avoids overstating realized revenue and makes the 41.42% `Cancelled`/`Returned` share transparent. |
| Partial-year `2025` coverage (`2025-01` to `2025-06`) | 231 rows (`19.25%`) | Use monthly/quarterly series or H1-vs-H1 comparisons (`2023 H1`, `2024 H1`, `2025 H1`) instead of raw annual totals for 2025. | Prevents misleading downward visual artifact in 2025 annual totals. |

---

## 5. Phase 1 Validation Results
- **Row Count Comparison:** Original = `1,200` rows; Prepared = `1,200` rows (`0` rows dropped).
- **Column Comparison:** Original = `14` columns; Prepared = `17` columns (`3` sensitive columns excluded, `6` non-destructive helper columns added).
- **Original Workbook Integrity:** `Dataset for Data Analytics.xlsx` remains unchanged (`107,744` bytes, `LastWriteTime: 2026-12-11 22:22:27`).
- **Metric Preservation:** Original `TotalPrice` sum = `1,264,761.96`; Prepared `TotalPrice` sum = `1,264,761.96`.
- **Null Preservation:** `309` `CouponCode` nulls preserved identically.
- **Sensitive Column Exclusion:** Confirmed `['CustomerID', 'ShippingAddress', 'TrackingNumber']` are absent from `data/orders_prepared.csv`.
