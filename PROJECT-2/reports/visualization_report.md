# Professional EDA Visualization Report — Phase 6

- **Dataset:** `data/processed/cleaned_dataset.csv` (`1200` rows × `14` columns)
- **Visual Standards:** 300 DPI PNGs, consistent palette, zero-based axes where applicable, no 3D or pie charts, all figures verified via Pillow.

## Verified Chart Inventory

| Chart File | Dimensions (px) | File Size (bytes) |
| --- | --- | --- |
| `outputs/charts/eda_01_totalprice_distribution.png` | `2850 × 1740` | `144,429` |
| `outputs/charts/eda_02_categorical_breakdown.png` | `3750 × 1440` | `190,679` |
| `outputs/charts/eda_03_correlation_heatmap.png` | `2869 × 1427` | `230,913` |
| `outputs/charts/eda_04_unitprice_vs_totalprice_by_quantity.png` | `2850 × 1650` | `459,379` |
| `outputs/charts/eda_05_totalprice_by_product_boxplot.png` | `2850 × 1560` | `114,661` |
| `outputs/charts/eda_06_monthly_trends.png` | `3450 × 1950` | `378,922` |

---

## 1. `eda_01_totalprice_distribution.png`
- **What is being measured:** Distribution of gross order `TotalPrice` across all `1,200` orders.
- **Why selected:** Histogram + aligned boxplot clearly shows both overall skewness and Tukey `1.5 * IQR` upper-tail observations.
- **What it shows:** A right-skewed distribution (`mean = 1053.97`, `median = 823.62`, `max = 3456.40`) with `8` observations above the `1.5 * IQR` upper fence (`3330.41`).
- **Evidence-based observation:** The mean exceeds the median by `230.35`, driven by high-quantity, high-unit-price orders.
- **Limitations:** Currency units are unspecified, and `TotalPrice` does not deduct `SAVE10`/`WINTER15` coupons or exclude `Cancelled`/`Returned` orders.

## 2. `eda_02_categorical_breakdown.png`
- **What is being measured:** Order counts and percentage shares across `Product` (`7` categories) and `OrderStatus` (`5` categories).
- **Why selected:** Horizontal bar charts allow exact count and percentage labels without overlapping category names.
- **What it shows:** `Product` counts range from `156` (`Phone`, `13.0%`) to `181` (`Printer`, `15.1%`); `OrderStatus` ranges from `231` (`Delivered`, `19.2%`) to `250` (`Cancelled`, `20.8%`).
- **Evidence-based observation:** `497` of `1,200` orders (`41.4%`) are either `Cancelled` (`250`) or `Returned` (`247`).
- **Limitations:** Counts treat all orders equally regardless of order value.

## 3. `eda_03_correlation_heatmap.png`
- **What is being measured:** Pairwise Pearson (`r`) and Spearman (`ρ`) correlations among `Quantity`, `UnitPrice`, `ItemsInCart`, and `TotalPrice` (`n = 1,200`).
- **Why selected:** Side-by-side heatmaps allow direct comparison of linear vs. monotonic relationships.
- **What it shows:** Strong correlation between `UnitPrice` and `TotalPrice` (`r = 0.717`, `ρ = 0.755`), moderate between `Quantity` and `ItemsInCart` (`r = 0.650`, `ρ = 0.636`), and near-zero between `Quantity` and `UnitPrice` (`r = 0.015`).
- **Evidence-based observation:** `UnitPrice` and `Quantity` vary independently (`r = 0.015`), while both drive `TotalPrice`.
- **Limitations:** Correlation does not imply causation; `TotalPrice` is mechanically defined as `Quantity * UnitPrice`.

## 4. `eda_04_unitprice_vs_totalprice_by_quantity.png`
- **What is being measured:** Relationship between `UnitPrice` and `TotalPrice`, stratified by `Quantity` (`1` to `5`).
- **Why selected:** Scatter plot colored by discrete `Quantity` reveals the exact deterministic linear rays behind `TotalPrice`.
- **What it shows:** Five distinct linear bands corresponding to `Quantity = 1, 2, 3, 4, 5` across `UnitPrice` (`11.39` to `699.93`).
- **Evidence-based observation:** All observations above the `TotalPrice` IQR upper fence (`3,330.41`) occur on the `Quantity = 5` line.
- **Limitations:** Overlapping points at lower `UnitPrice` values; `TotalPrice` reflects gross pre-discount amounts.

## 5. `eda_05_totalprice_by_product_boxplot.png`
- **What is being measured:** `TotalPrice` spread, median, and IQR across the `7` `Product` categories.
- **Why selected:** Grouped boxplots compare central tendency and dispersion across categories without clutter.
- **What it shows:** Median `TotalPrice` spans from `691.71` (`Phone`) to `928.58` (`Chair`), with largely overlapping IQRs across all `7` products.
- **Evidence-based observation:** No single product category dominates high-value orders; all 7 products have similar price spreads.
- **Limitations:** Includes `Cancelled` and `Returned` orders alongside fulfilled orders.

## 6. `eda_06_monthly_trends.png`
- **What is being measured:** Monthly order count and monthly gross `TotalPrice` from `2023-01` to `2025-06` (`30` months).
- **Why selected:** Two-panel line chart with zero-based y-axes shows temporal stability without exaggerating month-to-month fluctuations.
- **What it shows:** Monthly order counts fluctuate between `27` (`2025-01`) and `53` (`2024-06`), averaging `40.0` orders/month.
- **Evidence-based observation:** Order volume and gross `TotalPrice` move together month-over-month with no sustained upward or downward secular trend.
- **Limitations:** Monthly aggregation hides within-month variation, and gross `TotalPrice` includes non-fulfilled orders.
