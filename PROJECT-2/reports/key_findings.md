# Key Findings — DecodeLabs Data Analytics Project 2

This document summarizes the verified factual findings from Phases 1–6 of the Exploratory Data Analysis (EDA) on [Dataset for Data Analytics.xlsx](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_2/Dataset%20for%20Data_Analytics_Project_2.xlsx) and the cleaned working copy [cleaned_dataset.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_2/data/processed/cleaned_dataset.csv).

---

## 1. Dataset Overview
- **Source:** Single-sheet Excel workbook (`Sheet1`) containing **`1,200` rows** and **`14` columns** (`220,240` bytes in memory).
- **Time Span:** `2023-01-01` to `2025-06-30` (`911` calendar days, `671` distinct order dates across `30` months).
- **Structure:** `3` identifier columns (`OrderID`, `CustomerID`, `TrackingNumber`), `1` date column (`Date`), `4` numerical columns (`Quantity`, `UnitPrice`, `ItemsInCart`, `TotalPrice`), `5` categorical columns (`Product`, `PaymentMethod`, `OrderStatus`, `CouponCode`, `ReferralSource`), and `1` text column (`ShippingAddress`).
- **Evidence:** `reports/dataset_overview.md`, `outputs/analysis_results/data_dictionary.csv`.

---

## 2. Data Quality Findings
- **Structural Integrity:** `0` exact duplicate rows, `0` duplicate `OrderID` values (`1,200` unique), `0` duplicate `TrackingNumber` values (`1,200` unique), `0` whitespace/casing errors, `0` invalid dates, and `0` negative or zero numerical values.
- **Repeat Customers:** `1,189` unique `CustomerID` values across `1,200` orders (`22` rows belong to `11` customers with multiple orders on different dates).
- **Missingness:** Only `CouponCode` had missing values in the raw file (`309` rows, `25.75%`), which were preserved in `cleaned_dataset.csv` as `"No Coupon"` (`0` remaining missing values).
- **Domain Anomalies:**
  - `487` non-shipped orders (`250` `Cancelled`, `237` `Pending`) carry a non-null `TrackingNumber`.
  - `578` orders with discount codes (`286` `SAVE10`, `292` `WINTER15`) have `TotalPrice == round(Quantity * UnitPrice, 2)` (no discount subtracted).
  - All `1,200` `ShippingAddress` records end with `"Main St"` (`655` unique values).
- **Evidence:** `reports/data_quality_report.md`, `reports/cleaning_report.md`, `outputs/analysis_results/cleaning_log.csv`.

---

## 3. Important Numerical Patterns
- **`Quantity` (`1` to `5`):** Mean `2.9458`, Median `3.0`, Mode `1`, Std Dev `1.4076`, IQR `2.0` (approximately symmetric, skew `0.0279`).
- **`UnitPrice` (`11.39` to `699.93`):** Mean `356.4128`, Median `364.21`, Std Dev `197.1771`, IQR `335.5075` (approximately symmetric, skew `-0.0265`).
- **`ItemsInCart` (`1` to `10`):** Mean `5.4850`, Median `5.0`, Mode `5`, Std Dev `2.2820`, IQR `3.0` (approximately symmetric, skew `0.0009`); `ItemsInCart >= Quantity` for all `1,200` rows.
- **`TotalPrice` (`11.39` to `3,456.40`):** Mean `1,053.9683`, Median `823.615`, Std Dev `819.8566`, IQR `1,167.955` (right-skewed, skew `0.8914`).
- **Evidence:** `outputs/analysis_results/numerical_summary.csv`, `reports/descriptive_statistics_report.md`, `outputs/charts/eda_01_totalprice_distribution.png`.

---

## 4. Important Categorical Patterns
- **Near-Uniform Category Shares:** All `5` categorical variables are distributed nearly evenly across their respective categories:
  - `Product` (`7` categories): `Printer` (`181`, `15.08%`) to `Phone` (`156`, `13.00%`).
  - `PaymentMethod` (`5` categories): `Online` (`258`, `21.50%`) to `Gift Card` (`230`, `19.17%`).
  - `OrderStatus` (`5` categories): `Cancelled` (`250`, `20.83%`), `Returned` (`247`, `20.58%`), `Pending` (`237`, `19.75%`), `Shipped` (`235`, `19.58%`), `Delivered` (`231`, `19.25%`).
  - `CouponCode` (`4` categories): `FREESHIP` (`313`, `26.08%`), `No Coupon` (`309`, `25.75%`), `WINTER15` (`292`, `24.33%`), `SAVE10` (`286`, `23.83%`).
  - `ReferralSource` (`5` categories): `Instagram` (`259`, `21.58%`) to `Referral` (`222`, `18.50%`).
- **High Non-Fulfillment Rate:** Combined `Cancelled` (`250`) and `Returned` (`247`) orders total `497` of `1,200` orders (`41.42%`).
- **Evidence:** `outputs/analysis_results/categorical_summary.csv`, `outputs/charts/eda_02_categorical_breakdown.png`.

---

## 5. Time-Based Trends (`Date`)
- **Monthly Order Volume (`30` months):** Averages `40.0` orders/month, fluctuating between a low of `27` orders (`2025-01`) and a peak of `53` orders (`2024-06`, gross `TotalPrice` `68,068.54`).
- **Overall Trajectory:** No sustained upward or downward trend in order volume or gross `TotalPrice` across the `30`-month window.
- **Evidence:** `outputs/analysis_results/date_summary.csv`, `outputs/charts/eda_06_monthly_trends.png`.

---

## 6. Relationships Between Variables
- **`UnitPrice` vs. `TotalPrice`:** Strong positive correlation (Pearson `r = 0.7171`, Spearman `ρ = 0.7554`), driven by `TotalPrice = Quantity * UnitPrice`.
- **`Quantity` vs. `ItemsInCart`:** Moderate positive correlation (Pearson `r = 0.6501`, Spearman `ρ = 0.6365`), consistent with `ItemsInCart >= Quantity`.
- **`Quantity` vs. `TotalPrice`:** Moderate positive correlation (Pearson `r = 0.6153`, Spearman `ρ = 0.5993`).
- **`ItemsInCart` vs. `TotalPrice`:** Moderate positive correlation (Pearson `r = 0.3925`, Spearman `ρ = 0.3650`).
- **`Quantity` vs. `UnitPrice`:** Weak/negligible correlation (`r = 0.0146`, `ρ = 0.0150`), indicating order quantity and unit price vary independently.
- **`Product` vs. `UnitPrice`:** Mean `UnitPrice` across all `7` products falls in a narrow band (`329.61` for `Desk` to `375.22` for `Phone`).
- **Evidence:** `outputs/analysis_results/correlation_matrix.csv`, `outputs/charts/eda_03_correlation_heatmap.png`, `outputs/charts/eda_04_unitprice_vs_totalprice_by_quantity.png`, `outputs/charts/eda_05_totalprice_by_product_boxplot.png`.

---

## 7. Significant Outliers & Unusual Observations
- **High-Value `TotalPrice` Orders:** `8` orders (`0.67%`) exceed the `1.5 * IQR` upper fence (`3,330.4075`, max `3,456.40`), while `0` orders exceed `|Z-score| > 3.0`. All `8` are valid `Quantity = 5` high-unit-price orders, not data errors.
- **Evidence:** `outputs/analysis_results/outlier_analysis.csv`, `outputs/charts/eda_01_totalprice_distribution.png`.

---

## 8. Limitations of the Analysis
1. **Unspecified Currency & Units:** `UnitPrice` and `TotalPrice` have no stated currency.
2. **Gross vs. Net Revenue Ambiguity:** `TotalPrice` equals `Quantity * UnitPrice` even when `SAVE10` or `WINTER15` is present, and `41.42%` of orders are `Cancelled` or `Returned`.
3. **Synthetic / Sample Characteristics:** Uniform category proportions, uniform product price ranges, `"Main St"` addresses, and tracking numbers on `Cancelled`/`Pending` orders indicate synthetic or anonymized sample data; results should not be generalized as an entire real-world customer population.
4. **Association Only:** Correlation coefficients measure linear/monotonic association only and do not establish causation.
