# Univariate and Bivariate Pattern Analysis — Phase 5

- **Dataset Analyzed:** `data/processed/cleaned_dataset.csv` (`1200` rows × `14` columns, `0` missing values).
- **Correlation Strength Criteria:** `|r| < 0.30` = Weak / Negligible, `0.30 <= |r| < 0.70` = Moderate, `|r| >= 0.70` = Strong.

## Part A: Univariate Analysis

### 1. Numerical Distribution Shapes

| column_name | skewness | excess_kurtosis | distribution_shape | iqr | std_dev |
| --- | --- | --- | --- | --- | --- |
| Quantity | 0.0279 | -1.2946 | Approximately symmetric | 2.0 | 1.4076 |
| UnitPrice | -0.0265 | -1.191 | Approximately symmetric | 335.5075 | 197.1771 |
| ItemsInCart | 0.0009 | -0.7086 | Approximately symmetric | 3.0 | 2.282 |
| TotalPrice | 0.8914 | -0.0404 | Right-skewed (positively skewed) | 1167.955 | 819.8566 |

### 2. Outlier Analysis (`1.5 * IQR` and `|Z-score| > 3.0`)

| column_name | method | sample_size | q1 | q3 | iqr | iqr_lower_fence | iqr_upper_fence | iqr_outlier_count | iqr_outlier_pct | zscore_gt3_count | min_observed | max_observed | assessment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quantity | 1.5*IQR and \|Z-score\| > 3.0 | 1200 | 2.0 | 4.0 | 2.0 | -1.0 | 7.0 | 0 | 0.0 | 0 | 1.0 | 5.0 | No outliers |
| UnitPrice | 1.5*IQR and \|Z-score\| > 3.0 | 1200 | 186.0625 | 521.57 | 335.5075 | -317.1987 | 1024.8312 | 0 | 0.0 | 0 | 11.39 | 699.93 | No outliers |
| ItemsInCart | 1.5*IQR and \|Z-score\| > 3.0 | 1200 | 4.0 | 7.0 | 3.0 | -0.5 | 11.5 | 0 | 0.0 | 0 | 1.0 | 10.0 | No outliers |
| TotalPrice | 1.5*IQR and \|Z-score\| > 3.0 | 1200 | 410.52 | 1578.475 | 1167.955 | -1341.4125 | 3330.4075 | 8 | 0.67 | 0 | 11.39 | 3456.4 | Valid extreme observations (Quantity=5 with high UnitPrice); retained |

- **Chart:** `outputs/charts/univariate_numerical_distributions.png`
- **Chart:** `outputs/charts/univariate_categorical_distributions.png`

## Part B: Bivariate Analysis

### 1. Numerical vs. Numerical Correlations (`n = 1,200`, `0` missing)

| variable_1 | variable_2 | sample_size | pearson_r | pearson_strength | spearman_rho | spearman_strength |
| --- | --- | --- | --- | --- | --- | --- |
| Quantity | UnitPrice | 1200 | 0.0146 | Weak / Negligible | 0.015 | Weak / Negligible |
| Quantity | ItemsInCart | 1200 | 0.6501 | Moderate | 0.6365 | Moderate |
| Quantity | TotalPrice | 1200 | 0.6153 | Moderate | 0.5993 | Moderate |
| UnitPrice | ItemsInCart | 1200 | 0.0006 | Weak / Negligible | 0.0044 | Weak / Negligible |
| UnitPrice | TotalPrice | 1200 | 0.7171 | Strong | 0.7554 | Strong |
| ItemsInCart | TotalPrice | 1200 | 0.3925 | Moderate | 0.365 | Moderate |

- **Chart:** `outputs/charts/bivariate_numerical_scatter.png`

### 2. Categorical vs. Numerical Summaries

#### `Product` vs. `UnitPrice` & `TotalPrice`

| Product | orders | mean_unit_price | median_total_price | gross_total_price |
| --- | --- | --- | --- | --- |
| Chair | 178 | 355.66 | 928.58 | 195620.11 |
| Printer | 181 | 351.71 | 857.4 | 195612.61 |
| Laptop | 173 | 357.71 | 915.64 | 192126.56 |
| Tablet | 179 | 367.68 | 786.66 | 186568.95 |
| Monitor | 163 | 358.66 | 853.4 | 175651.41 |
| Desk | 170 | 329.61 | 784.39 | 167459.93 |
| Phone | 156 | 375.22 | 691.71 | 151722.39 |

#### `OrderStatus` vs. `TotalPrice`

| OrderStatus | orders | mean_total_price | gross_total_price |
| --- | --- | --- | --- |
| Cancelled | 250 | 1105.58 | 276396.21 |
| Pending | 237 | 1081.55 | 256328.15 |
| Shipped | 235 | 1047.49 | 246159.58 |
| Returned | 247 | 984.93 | 243277.7 |
| Delivered | 231 | 1050.22 | 242600.32 |

- **Chart:** `outputs/charts/bivariate_categorical_vs_totalprice.png`
- **Chart:** `outputs/charts/bivariate_categorical_crosstab.png`

### 3. Date vs. Numerical Monthly Trends
- **Peak Order Volume Month:** `2024-06` (`53` orders)
- **Lowest Order Volume Month:** `2025-01` (`27` orders)
- **Peak Gross Revenue Month:** `2024-06` (`68068.54`)
- **Chart:** `outputs/charts/bivariate_monthly_trends.png`

## Key Observed Patterns, Unexpected Findings & Limitations
1. **Strongest Observed Relationships (Mathematical / Structural):** `UnitPrice` vs `TotalPrice` (Pearson `r = 0.7171`, Spearman `ρ = 0.7554`, Strong) and `Quantity` vs `TotalPrice` (Pearson `r = 0.6153`, Spearman `ρ = 0.5993`, Moderate) reflect `TotalPrice = Quantity * UnitPrice`.
2. **Cart Size & Order Quantity (`Quantity` vs `ItemsInCart`):** Moderate positive correlation (Pearson `r = 0.6501`, Spearman `ρ = 0.6365`), consistent with `ItemsInCart >= Quantity` across all `1,200` orders.
3. **Unexpected Uniformity Across Categories:** `Product`, `PaymentMethod`, `OrderStatus`, `CouponCode`, and `ReferralSource` are nearly uniformly distributed, and `mean_unit_price` across the `7` products spans a narrow range (`329.61` to `375.22`) rather than distinct product price tiers.
4. **Limitations:**
   - Correlation does not imply causation.
   - `TotalPrice` does not deduct `SAVE10` or `WINTER15` discounts, and `41.42%` of orders are `Cancelled` (`250`) or `Returned` (`247`), so gross `TotalPrice` overstates realized net revenue.
