# Phase 0 – Dataset Audit Report

## 1. Workspace & Workbook Overview
- **Workbook Location & Filename:** `Dataset for Data Analytics.xlsx` (107,744 bytes) in the project root (`DecodeLabs_Data_Analytics_Project_4`).
- **Existing Code / Analysis:** None. No pre-existing scripts, notebooks, processed datasets, charts, or reports were found in the workspace.
- **Sheets:** `['Sheet1']` (single worksheet).
- **Dimensions:** **1,200 rows × 14 columns**.
- **Date Range:** `2023-01-01` to `2025-06-30` (all **30** calendar months from `2023-01` through `2025-06` are represented).
- **Total Recorded Gross Order Value (`TotalPrice` sum):** `1,264,761.96` (currency unit is not specified in the workbook).

---

## 2. Dataset Structure & Column Descriptions (Evidence-Based)

| Column | Pandas Dtype | Non-Null Count | Null Count | Unique Values | Evidence-Based Description & Sensitivity |
|---|---|---:|---:|---:|---|
| `OrderID` | `str` | 1,200 | 0 | 1,200 | Unique order identifier (`ORD200000`–`ORD201199` format). |
| `Date` | `datetime64[us]` | 1,200 | 0 | — | Order date (`2023-01-01` to `2025-06-30`). |
| `CustomerID` | `str` | 1,200 | 0 | 1,189 | Customer identifier. **Sensitive / PII:** exclude individual IDs from visualizations; aggregate only if needed. |
| `Product` | `str` | 1,200 | 0 | 7 | Product name (`Printer`, `Tablet`, `Chair`, `Laptop`, `Desk`, `Monitor`, `Phone`). |
| `Quantity` | `int64` | 1,200 | 0 | 5 | Integer units ordered per row (range: `1` to `5`). |
| `UnitPrice` | `float64` | 1,200 | 0 | — | Recorded price per unit (range: `11.39` to `699.93`). |
| `ShippingAddress` | `str` | 1,200 | 0 | 655 | Street address strings (redacted). **Sensitive / PII:** must not appear in visualizations or presentation outputs. |
| `PaymentMethod` | `str` | 1,200 | 0 | 5 | Payment method (`Online`, `Cash`, `Credit Card`, `Debit Card`, `Gift Card`). |
| `OrderStatus` | `str` | 1,200 | 0 | 5 | Order fulfillment/outcome status (`Cancelled`, `Returned`, `Pending`, `Shipped`, `Delivered`). |
| `TrackingNumber` | `str` | 1,200 | 0 | 1,200 | Unique shipment tracking code (`TRK...`). **Sensitive / Operational ID:** must not appear in visualizations or presentation outputs. |
| `ItemsInCart` | `int64` | 1,200 | 0 | 10 | Integer count of items in cart (range: `1` to `10`); always `>= Quantity`. |
| `CouponCode` | `str` | 891 | 309 | 3 (non-null) | Promotional code (`FREESHIP`, `WINTER15`, `SAVE10`) or missing (`NaN`). |
| `ReferralSource` | `str` | 1,200 | 0 | 5 | Acquisition/referral channel (`Instagram`, `Email`, `Google`, `Facebook`, `Referral`). |
| `TotalPrice` | `float64` | 1,200 | 0 | — | Recorded gross order value (`Quantity × UnitPrice`), range `11.39` to `3,456.40`. |

### Representative Records (Sensitive Columns Redacted)
`CustomerID`, `ShippingAddress`, and `TrackingNumber` are omitted below:

| OrderID | Date | Product | Quantity | UnitPrice | PaymentMethod | OrderStatus | ItemsInCart | CouponCode | ReferralSource | TotalPrice |
|---|---|---|---:|---:|---|---|---:|---|---|---:|
| ORD200000 | 2023-01-04 | Monitor | 5 | 570.62 | Debit Card | Shipped | 7 | SAVE10 | Instagram | 2,853.10 |
| ORD200001 | 2024-08-23 | Phone | 2 | 151.35 | Online | Shipped | 3 | SAVE10 | Referral | 302.70 |
| ORD200002 | 2024-02-27 | Tablet | 5 | 550.68 | Credit Card | Cancelled | 8 | FREESHIP | Email | 2,753.40 |

---

## 3. Data Quality Observations & Mathematical Checks

### Numeric Column Ranges
| Metric | Count | Mean | Std | Min | 25% | Median | 75% | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Quantity` | 1,200 | 2.95 | 1.41 | 1 | 2 | 3 | 4 | 5 |
| `UnitPrice` | 1,200 | 356.41 | 197.18 | 11.39 | 186.06 | 364.21 | 521.57 | 699.93 |
| `ItemsInCart` | 1,200 | 5.49 | 2.28 | 1 | 4 | 5 | 7 | 10 |
| `TotalPrice` | 1,200 | 1,053.97 | 819.86 | 11.39 | 410.52 | 823.62 | 1,578.48 | 3,456.40 |

### Categorical Distributions
- **`OrderStatus`:** `Cancelled` (250; `276,396.21`), `Returned` (247; `243,277.70`), `Pending` (237; `256,328.15`), `Shipped` (235; `246,159.58`), `Delivered` (231; `242,600.32`).
- **`Product`:** `Printer` (181), `Tablet` (179), `Chair` (178), `Laptop` (173), `Desk` (170), `Monitor` (163), `Phone` (156).
- **`PaymentMethod`:** `Online` (258), `Cash` (246), `Credit Card` (234), `Debit Card` (232), `Gift Card` (230).
- **`CouponCode`:** `FREESHIP` (313), `NaN` / missing (309), `WINTER15` (292), `SAVE10` (286).
- **`ReferralSource`:** `Instagram` (259), `Email` (250), `Google` (241), `Facebook` (228), `Referral` (222).

### Integrity Checks
1. **Duplicates:** `0` duplicate full rows; `0` duplicate `OrderID`s; `0` duplicate `TrackingNumber`s.
2. **Repeat Customers:** `1,189` unique `CustomerID`s across `1,200` orders (`11` customers appear twice; maximum `2` orders per customer).
3. **Non-Positive Values:** `0` rows with `Quantity <= 0`, `UnitPrice <= 0`, or `TotalPrice <= 0`.
4. **Cart vs. Quantity:** `0` rows where `ItemsInCart < Quantity`.
5. **`TotalPrice` Consistency (`Quantity × UnitPrice`):** **0 mismatches** beyond floating-point precision (`max |TotalPrice - Quantity × UnitPrice| = 4.55e-13`). `TotalPrice` is strictly equal to `Quantity × UnitPrice` on every row.
6. **Missing `CouponCode` (309 rows / 25.75%):** Consistent with orders placed without a coupon rather than missing-data corruption; however, note that even when `SAVE10` or `WINTER15` is present, `TotalPrice` still equals `Quantity × UnitPrice` (no discount is deducted in `TotalPrice`).

---

## 4. Verified Facts vs. Assumptions & Clarification Questions

### Verified Facts
- All 1,200 records are complete except `CouponCode` (309 nulls).
- `TotalPrice` equals `Quantity × UnitPrice` for 100% of rows, without coupon deductions.
- `Cancelled` (250) and `Returned` (247) orders together account for **497 of 1,200 orders (41.42%)** and **519,673.91 (41.09%)** of total recorded `TotalPrice`.
- Even `Cancelled` and `Pending` orders have populated `TrackingNumber`s (`1,200` unique tracking numbers across `1,200` rows).

### Assumptions & Questions Requiring Clarification
1. **Financial Meaning of `OrderStatus`:** The dataset does not define revenue recognition rules. We must **not** treat `TotalPrice` as recognized revenue; we should report it as **recorded gross order value** and segment by `OrderStatus` unless you specify a different treatment.
2. **Missing `CouponCode` Label:** Should `NaN` in `CouponCode` be labeled `"No Coupon"` in downstream analysis and charts?
3. **Currency Unit:** No currency symbol or code is stored in the workbook (e.g., USD vs. INR). Should values be displayed as generic currency (`$` or unlabelled numeric) or a specific currency?
4. **Coupon Mechanics:** Because `TotalPrice == Quantity × UnitPrice` even for `SAVE10` and `WINTER15`, we should **not** impute or subtract assumed 10%/15% discounts unless confirmed.

---

## 5. Potential Analytical Opportunities & Limitations

### Analytical Opportunities
- **Order Outcome & Fulfillment Breakdown:** Quantify how recorded gross order value (`TotalPrice`) and order volume split across `Delivered`, `Shipped`, `Pending`, `Returned`, and `Cancelled`.
- **Time-Series Trends (2023-01 to 2025-06):** Track monthly/quarterly order volume and recorded gross order value across the 30-month window.
- **Product Performance & Mix:** Compare order counts, units sold (`Quantity`), `UnitPrice` distributions, and return/cancellation rates across the 7 products.
- **Channel & Payment Patterns:** Examine `ReferralSource`, `PaymentMethod`, and `CouponCode` usage against order volume, order value, and `OrderStatus` (descriptive comparisons only—no causal claims).
- **Cart-to-Order Gap (`ItemsInCart` vs. `Quantity`):** Explore the difference between items placed in cart and units ordered per transaction.

### Limitations
- **No Cost, Margin, or Net Revenue Data:** Profit, COGS, shipping fees, and post-discount net revenue cannot be calculated.
- **No Causation:** Descriptive patterns (e.g., higher return rates by product or channel) cannot establish cause and effect.
- **Single-Item-Per-Row Structure:** Each `OrderID` has one `Product` row; multi-product baskets cannot be reconstructed beyond `ItemsInCart`.
- **Low Repeat Density:** Only 11 repeat customers (`2` orders max), limiting customer lifetime value or cohort retention analysis.

---

## 6. Recommended Next Steps & Proposed Project Structure

### Proposed Project Structure (Minimal & Modular)
```text
DecodeLabs_Data_Analytics_Project_4/
├── Dataset for Data Analytics.xlsx   # Original workbook (untouched)
├── reports/
│   ├── phase0_dataset_audit.md       # This Phase 0 audit report
│   └── scr_story_report.md           # Final SCR narrative report (later phase)
├── src/
│   └── run_analysis.py               # Modular analysis + chart generation script (later phase)
└── charts/                           # Verified PNG visualizations (later phase)
```

### Recommended Next Phase
1. Confirm the clarification items in Section 4 (`No Coupon` label, `OrderStatus` segmentation approach, currency display).
2. Proceed to **Phase 1 (Exploratory Data Analysis & Business Questions)** to compute verified summary tables and define the exact business questions and chart types before generating any visualizations.
