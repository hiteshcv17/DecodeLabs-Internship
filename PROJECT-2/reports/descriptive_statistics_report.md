# Descriptive Statistical Analysis Report — Phase 4

- **Dataset Analyzed:** `data/processed/cleaned_dataset.csv` (`1200` rows × `14` columns)
- **Scope Note:** Identifier columns (`OrderID`, `CustomerID`, `TrackingNumber`) and high-cardinality text (`ShippingAddress`, `655` unique values) are excluded from numerical/categorical distribution tables.

## 1. Numerical Columns Summary

| column_name | total_rows | non_null_count | mean | median | mode | std_dev | variance | min | max | range | p25 | p50 | p75 | iqr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quantity | 1200 | 1200 | 2.9458 | 3.0 | 1 | 1.4076 | 1.9812 | 1.0 | 5.0 | 4.0 | 2.0 | 3.0 | 4.0 | 2.0 |
| UnitPrice | 1200 | 1200 | 356.4128 | 364.21 | Multiple (7 values, freq=2) | 197.1771 | 38878.8271 | 11.39 | 699.93 | 688.54 | 186.0625 | 364.21 | 521.57 | 335.5075 |
| ItemsInCart | 1200 | 1200 | 5.485 | 5.0 | 5 | 2.282 | 5.2074 | 1.0 | 10.0 | 9.0 | 4.0 | 5.0 | 7.0 | 3.0 |
| TotalPrice | 1200 | 1200 | 1053.9683 | 823.615 | Multiple (5 values, freq=2) | 819.8566 | 672164.7763 | 11.39 | 3456.4 | 3445.01 | 410.52 | 823.615 | 1578.475 | 1167.955 |

### Factual Interpretations (Numerical)
- `Quantity` ranges from `1` to `5` (mean `2.95`, median `3`, IQR `2`), with `1` as the most frequent quantity.
- `UnitPrice` spans `11.39` to `699.93` (mean `356.41`, median `364.21`, std dev `197.18`).
- `ItemsInCart` ranges from `1` to `10` (mean `5.485`, median `5`, IQR `3`), with `5` as the most frequent count.
- `TotalPrice` ranges from `11.39` to `3456.40` (mean `1053.97`, median `823.62`, std dev `819.86`, IQR `1167.96`). The mean exceeds the median, indicating right-skewness.

## 2. Categorical Columns Overview

| column_name | total_rows | non_null_count | unique_values | most_frequent_category | top_count | top_percentage |
| --- | --- | --- | --- | --- | --- | --- |
| Product | 1200 | 1200 | 7 | Printer | 181 | 15.08 |
| PaymentMethod | 1200 | 1200 | 5 | Online | 258 | 21.5 |
| OrderStatus | 1200 | 1200 | 5 | Cancelled | 250 | 20.83 |
| CouponCode | 1200 | 1200 | 4 | FREESHIP | 313 | 26.08 |
| ReferralSource | 1200 | 1200 | 5 | Instagram | 259 | 21.58 |

### Detailed Frequency & Percentage Distributions

| column_name | category | count | percentage | non_null_count | unique_values |
| --- | --- | --- | --- | --- | --- |
| Product | Printer | 181 | 15.08 | 1200 | 7 |
| Product | Tablet | 179 | 14.92 | 1200 | 7 |
| Product | Chair | 178 | 14.83 | 1200 | 7 |
| Product | Laptop | 173 | 14.42 | 1200 | 7 |
| Product | Desk | 170 | 14.17 | 1200 | 7 |
| Product | Monitor | 163 | 13.58 | 1200 | 7 |
| Product | Phone | 156 | 13.0 | 1200 | 7 |
| PaymentMethod | Online | 258 | 21.5 | 1200 | 5 |
| PaymentMethod | Cash | 246 | 20.5 | 1200 | 5 |
| PaymentMethod | Credit Card | 234 | 19.5 | 1200 | 5 |
| PaymentMethod | Debit Card | 232 | 19.33 | 1200 | 5 |
| PaymentMethod | Gift Card | 230 | 19.17 | 1200 | 5 |
| OrderStatus | Cancelled | 250 | 20.83 | 1200 | 5 |
| OrderStatus | Returned | 247 | 20.58 | 1200 | 5 |
| OrderStatus | Pending | 237 | 19.75 | 1200 | 5 |
| OrderStatus | Shipped | 235 | 19.58 | 1200 | 5 |
| OrderStatus | Delivered | 231 | 19.25 | 1200 | 5 |
| CouponCode | FREESHIP | 313 | 26.08 | 1200 | 4 |
| CouponCode | No Coupon | 309 | 25.75 | 1200 | 4 |
| CouponCode | WINTER15 | 292 | 24.33 | 1200 | 4 |
| CouponCode | SAVE10 | 286 | 23.83 | 1200 | 4 |
| ReferralSource | Instagram | 259 | 21.58 | 1200 | 5 |
| ReferralSource | Email | 250 | 20.83 | 1200 | 5 |
| ReferralSource | Google | 241 | 20.08 | 1200 | 5 |
| ReferralSource | Facebook | 228 | 19.0 | 1200 | 5 |
| ReferralSource | Referral | 222 | 18.5 | 1200 | 5 |

### Factual Interpretations (Categorical)
- All 5 categorical columns show relatively balanced distributions across their categories.
- `Product` counts range between `156` (`Phone`, `13.00%`) and `181` (`Printer`, `15.08%`).
- `OrderStatus` is distributed across `Cancelled` (`250`, `20.83%`), `Returned` (`247`, `20.58%`), `Pending` (`237`, `19.75%`), `Shipped` (`235`, `19.58%`), and `Delivered` (`231`, `19.25%`).
- `CouponCode` has `FREESHIP` (`313`, `26.08%`), `No Coupon` (`309`, `25.75%`), `WINTER15` (`292`, `24.33%`), and `SAVE10` (`286`, `23.83%`).

## 3. Date Coverage & Monthly Frequency (`Date`)
- **Earliest Date:** `2023-01-01`
- **Latest Date:** `2025-06-30`
- **Date Coverage:** `911` days (`671` distinct order dates across `30` months)
- **Monthly Order Volume:** Min `27`, Max `53`, Mean `40.0` orders/month.

| year_month | order_count | percentage |
| --- | --- | --- |
| 2023-01 | 47 | 3.92 |
| 2023-02 | 37 | 3.08 |
| 2023-03 | 43 | 3.58 |
| 2023-04 | 31 | 2.58 |
| 2023-05 | 49 | 4.08 |
| 2023-06 | 45 | 3.75 |
| 2023-07 | 44 | 3.67 |
| 2023-08 | 51 | 4.25 |
| 2023-09 | 29 | 2.42 |
| 2023-10 | 47 | 3.92 |
| 2023-11 | 41 | 3.42 |
| 2023-12 | 46 | 3.83 |
| 2024-01 | 32 | 2.67 |
| 2024-02 | 32 | 2.67 |
| 2024-03 | 36 | 3.0 |
| 2024-04 | 50 | 4.17 |
| 2024-05 | 34 | 2.83 |
| 2024-06 | 53 | 4.42 |
| 2024-07 | 43 | 3.58 |
| 2024-08 | 28 | 2.33 |
| 2024-09 | 44 | 3.67 |
| 2024-10 | 31 | 2.58 |
| 2024-11 | 35 | 2.92 |
| 2024-12 | 41 | 3.42 |
| 2025-01 | 27 | 2.25 |
| 2025-02 | 37 | 3.08 |
| 2025-03 | 49 | 4.08 |
| 2025-04 | 32 | 2.67 |
| 2025-05 | 37 | 3.08 |
| 2025-06 | 49 | 4.08 |
