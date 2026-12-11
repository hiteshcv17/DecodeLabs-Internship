# Data Preparation and Cleaning Report — Phase 3

## 1. Source & Output Summary
- **Original Dataset (untouched):** `Dataset for Data Analytics.xlsx` (`1200` rows × `14` columns)
- **Cleaned Working Dataset:** `data/processed/cleaned_dataset.csv` (`1200` rows × `14` columns)
- **Remaining Missing Values:** `0`
- **Remaining Exact Duplicate Rows:** `0`

## 2. Cleaning Audit Trail

| step_id | column_name | operation | rows_affected | reason | rows_before | rows_after |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | CouponCode | Fill NaN with 'No Coupon' | 309 | Preserve meaningful missingness (25.75% of orders) as an explicit category. | 1200 | 1200 |
| 2 | Date | Format datetime as YYYY-MM-DD string for CSV export | 1200 | Ensure consistent ISO-8601 date representation across downstream tools. | 1200 | 1200 |
| 3 | ALL | Retain all rows, identifiers, and statistical outliers unchanged | 0 | Phase 2 found 0 exact duplicates, 0 whitespace/case errors, and 8 valid high-value TotalPrice orders. | 1200 | 1200 |

## 3. Validation Checks
- Row count preserved: `1200` -> `1200`
- Column count preserved: `14` -> `14`
- `CouponCode` unique values after cleaning: `['FREESHIP', 'No Coupon', 'SAVE10', 'WINTER15']`
