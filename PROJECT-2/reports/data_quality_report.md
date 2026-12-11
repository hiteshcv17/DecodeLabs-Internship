# Data Quality Audit Report — Phase 2

- **Dataset:** `Dataset for Data Analytics.xlsx` (`1200` rows × `14` columns)
- **Audit Scope:** Read-only validation (no records were modified or deleted).

## 1. Missing Values Audit
Method: Evaluated `isna().sum()` and `(isna().sum() / len(df)) * 100` for all 14 columns. Threshold for high missingness flagged at `>= 20%`.

| column_name | non_null_count | missing_count | missing_percentage | high_missingness_flag |
| --- | --- | --- | --- | --- |
| OrderID | 1200 | 0 | 0.0 | False |
| Date | 1200 | 0 | 0.0 | False |
| CustomerID | 1200 | 0 | 0.0 | False |
| Product | 1200 | 0 | 0.0 | False |
| Quantity | 1200 | 0 | 0.0 | False |
| UnitPrice | 1200 | 0 | 0.0 | False |
| ShippingAddress | 1200 | 0 | 0.0 | False |
| PaymentMethod | 1200 | 0 | 0.0 | False |
| OrderStatus | 1200 | 0 | 0.0 | False |
| TrackingNumber | 1200 | 0 | 0.0 | False |
| ItemsInCart | 1200 | 0 | 0.0 | False |
| CouponCode | 891 | 309 | 25.75 | True |
| ReferralSource | 1200 | 0 | 0.0 | False |
| TotalPrice | 1200 | 0 | 0.0 | False |

## 2. Duplicate Records Audit
Method: Evaluated `df.duplicated()` across all 14 columns, each identifier column (`OrderID`, `CustomerID`, `TrackingNumber`), and candidate business keys.

| check_scope | columns_checked | duplicate_row_count | extra_duplicate_occurrences | unique_values | classification | notes |
| --- | --- | --- | --- | --- | --- | --- |
| Exact full-row duplicates | ALL (14 columns) | 0 | 0 | 1200 | Clean | No identical rows found across all 14 columns. |
| Identifier column: OrderID | OrderID | 0 | 0 | 1200 | Clean | All 1200 values are unique. |
| Identifier column: CustomerID | CustomerID | 22 | 11 | 1189 | Expected / Potential Anomaly | 11 repeat-customer orders (22 rows share a CustomerID); normal in order tables unless 1 order per customer is expected. |
| Identifier column: TrackingNumber | TrackingNumber | 0 | 0 | 1200 | Clean | All 1200 values are unique. |
| Business key: CustomerID + Date | CustomerID, Date | 0 | 0 | 1200 | Clean | No duplicate combinations found. |
| Business key: CustomerID + Date + Product | CustomerID, Date, Product | 0 | 0 | 1200 | Clean | No duplicate combinations found. |
| Business key: Date + Product + UnitPrice + ShippingAddress | Date, Product, UnitPrice, ShippingAddress | 0 | 0 | 1200 | Clean | No duplicate combinations found. |

## 3. Numerical Validation Summary
Method: Computed min, quartiles, max, negative counts (`< 0`), and zero counts (`== 0`) for all 4 numerical columns.

| column_name | min | q1 | median | q3 | max | negative_count | zero_count |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Quantity | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 0 | 0 |
| UnitPrice | 11.39 | 186.0625 | 364.21 | 521.57 | 699.93 | 0 | 0 |
| ItemsInCart | 1.0 | 4.0 | 5.0 | 7.0 | 10.0 | 0 | 0 |
| TotalPrice | 11.39 | 410.52 | 823.615 | 1578.475 | 3456.4 | 0 | 0 |

## 4. Outlier Detection Summary
Method: Applied Tukey `1.5 * IQR` fences (`[Q1 - 1.5*IQR, Q3 + 1.5*IQR]`) and standardized `|Z-score| > 3.0`. Extreme values are not automatically classified as errors.

| column_name | iqr_lower_fence | iqr_upper_fence | iqr_outlier_count | zscore_gt3_count |
| --- | --- | --- | --- | --- |
| Quantity | -1.0 | 7.0 | 0 | 0 |
| UnitPrice | -317.2 | 1024.83 | 0 | 0 |
| ItemsInCart | -0.5 | 11.5 | 0 | 0 |
| TotalPrice | -1341.41 | 3330.41 | 8 | 0 |

## 5. Comprehensive Quality & Consistency Checks

| check_category | check_name | method | affected_rows | status | classification | details |
| --- | --- | --- | --- | --- | --- | --- |
| Consistency | Leading/trailing whitespace in string columns | Compare str(val) != str(val).strip() on non-null string columns | 0 | Pass | Clean | None found. |
| Consistency | Categorical capitalization/spelling consistency | Compare nunique(raw) vs nunique(strip().lower()) for categorical columns | 0 | Pass | Clean | All categorical values have consistent casing. |
| Consistency | Date parsing & validity | pd.to_datetime(errors='coerce') and inspect min/max bounds | 0 | Pass | Clean | 0 unparseable dates; range 2023-01-01 to 2025-06-30. |
| Numerical Validation | Negative values in numeric columns | Count values < 0 across Quantity, UnitPrice, ItemsInCart, TotalPrice | 0 | Pass | Clean | No negative values found in any numeric column. |
| Numerical Validation | Zero values in numeric columns | Count values == 0 across Quantity, UnitPrice, ItemsInCart, TotalPrice | 0 | Pass | Clean | No zero values found in any numeric column. |
| Numerical Validation | TotalPrice == round(Quantity * UnitPrice, 2) | Compare TotalPrice rounded to 2 decimals with Quantity * UnitPrice | 0 | Pass | Clean | Exact match for all 1,200 rows; note that CouponCode discounts are not deducted from TotalPrice. |
| Numerical Validation | ItemsInCart >= Quantity | Count rows where ItemsInCart < Quantity | 0 | Pass | Clean | 0 rows have ItemsInCart < Quantity. |
| Domain Consistency | TrackingNumber present on Cancelled/Pending orders | Count rows where OrderStatus in ['Cancelled', 'Pending'] and TrackingNumber is non-null | 487 | Review | Potential Anomaly | 250 Cancelled and 237 Pending orders have a TrackingNumber assigned (may reflect pre-generated labels or synthetic data). |
| Domain Consistency | Discount CouponCode with unadjusted TotalPrice | Count rows with SAVE10 or WINTER15 where TotalPrice == Quantity * UnitPrice | 578 | Review | Potential Anomaly | 286 SAVE10 and 292 WINTER15 rows have TotalPrice == Quantity * UnitPrice (gross before discount or UnitPrice already net). |
| Domain Consistency | Uniform 'Main St' suffix in ShippingAddress | Count rows where ShippingAddress ends with 'Main St' | 1200 | Review | Potential Anomaly | All 1,200 rows use '<number> Main St' format (655 unique addresses), indicating synthetic/anonymized addresses. |
| Outlier Detection | Outliers in Quantity (IQR & Z-score) | 1.5*IQR fence and \|Z-score\| > 3.0 | 0 | Pass | Clean | IQR outliers: 0 (fence [-1.00, 7.00]); \|Z\|>3 outliers: 0. |
| Outlier Detection | Outliers in UnitPrice (IQR & Z-score) | 1.5*IQR fence and \|Z-score\| > 3.0 | 0 | Pass | Clean | IQR outliers: 0 (fence [-317.20, 1024.83]); \|Z\|>3 outliers: 0. |
| Outlier Detection | Outliers in ItemsInCart (IQR & Z-score) | 1.5*IQR fence and \|Z-score\| > 3.0 | 0 | Pass | Clean | IQR outliers: 0 (fence [-0.50, 11.50]); \|Z\|>3 outliers: 0. |
| Outlier Detection | Outliers in TotalPrice (IQR & Z-score) | 1.5*IQR fence and \|Z-score\| > 3.0 | 8 | Review | Potential Anomaly (Valid Extreme Value) | IQR outliers: 8 (fence [-1341.41, 3330.41]); \|Z\|>3 outliers: 0. |

## 6. Summary: Confirmed Errors vs. Potential Anomalies
- **Confirmed Structural/Formatting Errors:** `0` (no duplicate `OrderID` or `TrackingNumber`, no exact duplicate rows, no invalid dates, no negative/zero numeric values, no whitespace or casing inconsistencies).
- **Missingness:** Only `CouponCode` has missing values (`309` rows, `25.75%`), which likely indicates orders placed without a coupon.
- **Potential Anomalies Requiring Business Confirmation:**
  1. `487` non-shipped orders (`250` `Cancelled`, `237` `Pending`) have a non-null unique `TrackingNumber`.
  2. `578` orders with discount coupon codes (`286` `SAVE10`, `292` `WINTER15`) have `TotalPrice == round(Quantity * UnitPrice, 2)` (no discount deducted in `TotalPrice`).
  3. All `1,200` `ShippingAddress` values follow `<number> Main St` (`655` unique strings), indicating synthetic/anonymized address data.
  4. `TotalPrice` shows `8` values above the `1.5 * IQR` upper fence (`3330.41`, max `3456.40`), all of which are valid products of `Quantity = 5` and high `UnitPrice` (`|Z| <= 3.0`).
  5. `22` rows (`11` repeat `CustomerID` values) represent customers with multiple orders; `0` rows share the same `(CustomerID, Date)` combination.
