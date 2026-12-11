# DecodeLabs – Data Analytics Project 2: Final Exploratory Data Analysis Report

## 1. Project Title
**DecodeLabs – Data Analytics Project 2: Exploratory Data Analysis of E-Commerce Order Data**

---

## 2. Executive Summary
An end-to-end, reproducible Exploratory Data Analysis (EDA) was conducted on [Dataset for Data Analytics.xlsx](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_2/Dataset%20for%20Data_Analytics_Project_2.xlsx) (`1,200` order records across `14` columns, spanning `2023-01-01` to `2025-06-30`). The dataset is structurally clean (`0` exact duplicates, `0` invalid dates, `0` negative or zero numerical values), with missing values confined solely to `CouponCode` (`309` rows, `25.75%`), which were preserved as `"No Coupon"` in [cleaned_dataset.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_2/data/processed/cleaned_dataset.csv). Gross order value (`TotalPrice`) is right-skewed (`mean = 1,053.97`, `median = 823.62`, `max = 3,456.40`), driven by `UnitPrice` (`r = 0.7171`) and `Quantity` (`r = 0.6153`). Notably, `41.42%` (`497` of `1,200`) of orders are `Cancelled` or `Returned`, `TotalPrice` does not deduct discount codes, and all categories and product prices exhibit near-uniform synthetic-like distributions.

---

## 3. Project Objectives
1. Inspect and document the raw dataset schema, types, and potential ambiguities without modifying the source file.
2. Conduct a comprehensive data quality audit (missingness, duplicates, consistency, numerical bounds, and outliers).
3. Apply a transparent, logged cleaning strategy on a working copy.
4. Compute exact descriptive statistics, univariate distributions, bivariate relationships, and time-based trends.
5. Produce high-resolution visualizations and evidence-backed business insights with explicit limitations.

---

## 4. Dataset Description
- **Source File:** `Dataset for Data Analytics.xlsx` (`Sheet1`, `107,744` bytes on disk, `220,240` bytes in memory).
- **Dimensions:** `1,200` rows × `14` columns.
- **Time Coverage:** `2023-01-01` to `2025-06-30` (`911` days, `671` distinct dates, `30` months).
- **Column Groups:** `3` identifiers (`OrderID`, `CustomerID`, `TrackingNumber`), `1` date (`Date`), `4` numerical (`Quantity`, `UnitPrice`, `ItemsInCart`, `TotalPrice`), `5` categorical (`Product`, `PaymentMethod`, `OrderStatus`, `CouponCode`, `ReferralSource`), and `1` text (`ShippingAddress`).

---

## 5. Data Dictionary Summary
| Column | Data Type | Non-Null | Missing | Unique | Description |
| --- | --- | ---: | ---: | ---: | --- |
| `OrderID` | `str` | 1,200 | 0 | 1,200 | Unique order ID (`ORD######`) |
| `Date` | `datetime64[us]` | 1,200 | 0 | 671 | Order date (`2023-01-01` to `2025-06-30`) |
| `CustomerID` | `str` | 1,200 | 0 | 1,189 | Customer ID (`C#####`) |
| `Product` | `str` | 1,200 | 0 | 7 | Product category |
| `Quantity` | `int64` | 1,200 | 0 | 5 | Units ordered (`1` to `5`) |
| `UnitPrice` | `float64` | 1,200 | 0 | 1,193 | Unit price (`11.39` to `699.93`) |
| `ShippingAddress` | `str` | 1,200 | 0 | 655 | Street address (`<number> Main St`) |
| `PaymentMethod` | `str` | 1,200 | 0 | 5 | Payment method |
| `OrderStatus` | `str` | 1,200 | 0 | 5 | Order status |
| `TrackingNumber` | `str` | 1,200 | 0 | 1,200 | Unique tracking ID (`TRK########`) |
| `ItemsInCart` | `int64` | 1,200 | 0 | 10 | Cart item count (`1` to `10`; `>= Quantity`) |
| `CouponCode` | `str` | 891 | 309 | 3 | Promo code (`FREESHIP`, `WINTER15`, `SAVE10`) |
| `ReferralSource` | `str` | 1,200 | 0 | 5 | Acquisition/referral channel |
| `TotalPrice` | `float64` | 1,200 | 0 | 1,195 | Gross order total (`Quantity * UnitPrice`) |

---

## 6. Data Quality Assessment
- **Confirmed Structural/Formatting Errors:** `0` (no exact duplicates, no duplicate `OrderID` or `TrackingNumber`, no whitespace or casing issues, no invalid dates, no negative or zero numeric values).
- **Missingness:** Only `CouponCode` had missing values (`309` rows, `25.75%`).
- **Repeat Customers:** `22` rows belong to `11` repeat `CustomerID`s across distinct dates (`0` duplicate `(CustomerID, Date)` pairs).
- **Domain Anomalies Identified:**
  1. `487` non-shipped orders (`250` `Cancelled`, `237` `Pending`) have non-null `TrackingNumber` values.
  2. `578` discount-coupon orders (`286` `SAVE10`, `292` `WINTER15`) have `TotalPrice == round(Quantity * UnitPrice, 2)`.
  3. All `1,200` `ShippingAddress` entries end with `"Main St"`.

---

## 7. Cleaning Methodology
All cleaning operated on a deep copy of the original workbook (`src/phase3_cleaning.py`), logged in `outputs/analysis_results/cleaning_log.csv`:
1. **`CouponCode` missingness:** Replaced `309` `NaN` values with `"No Coupon"` to preserve meaningful missingness without silently dropping rows in categorical analyses.
2. **`Date` formatting:** Formatted as ISO `YYYY-MM-DD` for consistent CSV export.
3. **Preservation:** Retained all `1,200` rows, all identifiers, and all `8` valid `TotalPrice` IQR outliers without modification.
- **Post-Cleaning Validation:** `1,200` rows × `14` columns, `0` remaining missing values, `0` exact duplicates.

---

## 8. Descriptive Statistics
| Column | Mean | Median | Mode | Std Dev | Min | Max | P25 | P75 | IQR |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quantity` | 2.9458 | 3.000 | 1 | 1.4076 | 1.00 | 5.00 | 2.0000 | 4.000 | 2.0000 |
| `UnitPrice` | 356.4128 | 364.210 | Multiple (freq=2) | 197.1771 | 11.39 | 699.93 | 186.0625 | 521.570 | 335.5075 |
| `ItemsInCart` | 5.4850 | 5.000 | 5 | 2.2820 | 1.00 | 10.00 | 4.0000 | 7.000 | 3.0000 |
| `TotalPrice` | 1053.9683 | 823.615 | Multiple (freq=2) | 819.8566 | 11.39 | 3456.40 | 410.5200 | 1578.475 | 1167.9550 |

---

## 9. Distribution Analysis
- **Numerical:** `Quantity` (`skew = 0.0279`), `UnitPrice` (`skew = -0.0265`), and `ItemsInCart` (`skew = 0.0009`) are approximately symmetric. `TotalPrice` is right-skewed (`skew = 0.8914`), with its mean (`1,053.97`) exceeding its median (`823.62`).
- **Categorical:** All 5 categorical variables are nearly uniformly distributed:
  - `Product`: `Printer` (`181`, `15.08%`) to `Phone` (`156`, `13.00%`).
  - `PaymentMethod`: `Online` (`258`, `21.50%`) to `Gift Card` (`230`, `19.17%`).
  - `OrderStatus`: `Cancelled` (`250`, `20.83%`), `Returned` (`247`, `20.58%`), `Pending` (`237`, `19.75%`), `Shipped` (`235`, `19.58%`), `Delivered` (`231`, `19.25%`).
  - `CouponCode`: `FREESHIP` (`313`, `26.08%`), `No Coupon` (`309`, `25.75%`), `WINTER15` (`292`, `24.33%`), `SAVE10` (`286`, `23.83%`).
  - `ReferralSource`: `Instagram` (`259`, `21.58%`) to `Referral` (`222`, `18.50%`).

---

## 10. Trend and Relationship Analysis
- **Monthly Trends (`2023-01` to `2025-06`):** Order volume averages `40.0` orders/month (min `27` in `2025-01`, max `53` in `2024-06` with gross `TotalPrice` `68,068.54`), with no sustained upward or downward trend.
- **Correlations (`n = 1,200`, `0` missing):**
  - `UnitPrice` vs. `TotalPrice`: Strong positive (Pearson `r = 0.7171`, Spearman `ρ = 0.7554`).
  - `Quantity` vs. `ItemsInCart`: Moderate positive (`r = 0.6501`, `ρ = 0.6365`).
  - `Quantity` vs. `TotalPrice`: Moderate positive (`r = 0.6153`, `ρ = 0.5993`).
  - `ItemsInCart` vs. `TotalPrice`: Moderate positive (`r = 0.3925`, `ρ = 0.3650`).
  - `Quantity` vs. `UnitPrice`: Weak/negligible (`r = 0.0146`, `ρ = 0.0150`).

---

## 11. Outlier Analysis
- Using Tukey `1.5 * IQR` and `|Z-score| > 3.0`: `Quantity`, `UnitPrice`, and `ItemsInCart` have `0` outliers.
- `TotalPrice` has `8` observations (`0.67%`) above the `1.5 * IQR` upper fence (`3,330.4075`, max `3,456.40`) and `0` observations with `|Z| > 3.0`. All `8` are valid `Quantity = 5` high-unit-price orders and were retained.

---

## 12. Visualizations with Interpretations
All 6 visualizations in `outputs/charts/` were generated at `300 DPI` and verified via Pillow:
1. **`eda_01_totalprice_distribution.png`:** Shows right-skewed `TotalPrice` and the `8` valid orders above the `3,330.41` IQR fence.
2. **`eda_02_categorical_breakdown.png`:** Shows near-uniform `Product` shares (`13.0%`–`15.1%`) and `41.4%` combined `Cancelled`/`Returned` orders.
3. **`eda_03_correlation_heatmap.png`:** Confirms strong/moderate `TotalPrice` drivers (`UnitPrice`, `Quantity`) and independence of `Quantity` vs. `UnitPrice`.
4. **`eda_04_unitprice_vs_totalprice_by_quantity.png`:** Reveals the 5 exact linear rays (`Quantity = 1..5`) forming `TotalPrice`.
5. **`eda_05_totalprice_by_product_boxplot.png`:** Shows overlapping `TotalPrice` IQRs across all `7` products (`median` `691.71`–`928.58`).
6. **`eda_06_monthly_trends.png`:** Shows stable monthly order volume (`27`–`53`) and gross revenue over `30` months on zero-based y-axes.

---

## 13. Key Findings
1. `TotalPrice` is right-skewed (`mean = 1,053.97` vs. `median = 823.62`) because it equals `Quantity * UnitPrice`.
2. `41.42%` of orders (`497` of `1,200`, `519,673.91` gross `TotalPrice`) are `Cancelled` or `Returned`.
3. `SAVE10` and `WINTER15` coupons (`578` orders) do not reduce recorded `TotalPrice`.
4. Near-uniform category shares, narrow product mean prices (`329.61`–`375.22`), `"Main St"` addresses, and tracking numbers on `487` non-shipped orders indicate synthetic/anonymized data.

---

## 14. Recommendations
1. **Separate fulfilled vs. non-fulfilled orders** when reporting revenue (`Delivered`/`Shipped` vs. `Cancelled`/`Returned`/`Pending`).
2. **Report median and IQR alongside mean** for `TotalPrice` to avoid distortion from right-skewness.
3. **Confirm data definitions** (currency units, pre- vs. post-discount `UnitPrice`/`TotalPrice`, and synthetic-sample status) with the data owner before operational use.

---

## 15. Limitations
- Unspecified currency units for `UnitPrice` and `TotalPrice`.
- Ambiguity around discount application in `TotalPrice`.
- Synthetic/anonymized characteristics limit generalization to a real-world customer population.
- Correlation measures association only, not causation.

---

## 16. Conclusion
The DecodeLabs Project 2 EDA pipeline is complete, verified, and reproducible. All 6 Python phase scripts execute cleanly against the unmodified original Excel dataset, producing validated CSV summaries, `300 DPI` visualizations, and traceable Markdown reports.
