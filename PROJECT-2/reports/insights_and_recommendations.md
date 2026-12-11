# Insights and Recommendations — DecodeLabs Data Analytics Project 2

This report translates the verified findings from Phases 1–6 into structured business insights, clearly separating **measured facts** from **interpretations** and **data-supported recommendations**.

---

## Major Insights

### Insight 1: Gross Order Value Is Driven by Both Unit Price and Quantity, Creating a Right-Skewed Revenue Profile
- **Supporting Statistics:** `TotalPrice` mean `1,053.97` vs. median `823.62` (skewness `0.8914`, max `3,456.40`); `UnitPrice` vs. `TotalPrice` (Pearson `r = 0.7171`, Spearman `ρ = 0.7554`); `Quantity` vs. `TotalPrice` (`r = 0.6153`, `ρ = 0.5993`).
- **Relevant Columns:** `TotalPrice`, `UnitPrice`, `Quantity`.
- **Evidence Source:** `outputs/analysis_results/numerical_summary.csv`, `outputs/analysis_results/correlation_matrix.csv`, `outputs/charts/eda_01_totalprice_distribution.png`, `outputs/charts/eda_04_unitprice_vs_totalprice_by_quantity.png`.
- **Plain-Language Explanation:** Because `TotalPrice` equals `Quantity * UnitPrice` across all `1,200` orders, a small number of `Quantity = 5` high-unit-price orders (including `8` orders above `3,330.41`) pull the average order value well above the typical (median) order.
- **Why It Matters:** Using only the mean (`1,053.97`) to summarize typical order size overstates what a typical order looks like compared to the median (`823.62`).

---

### Insight 2: Over Two-Fifths of Orders Are Cancelled or Returned
- **Supporting Statistics:** `Cancelled`: `250` orders (`20.83%`, gross `TotalPrice` `276,396.21`); `Returned`: `247` orders (`20.58%`, gross `TotalPrice` `243,277.70`); combined `497` of `1,200` orders (`41.42%`). Only `466` orders (`38.83%`) are `Shipped` (`235`) or `Delivered` (`231`), with `237` (`19.75%`) `Pending`.
- **Relevant Columns:** `OrderStatus`, `TotalPrice`.
- **Evidence Source:** `outputs/analysis_results/categorical_summary.csv`, `reports/pattern_analysis.md`, `outputs/charts/eda_02_categorical_breakdown.png`.
- **Plain-Language Explanation:** Nearly as many orders are cancelled or returned (`497`) as are shipped or delivered (`466`).
- **Why It Matters:** Summing `TotalPrice` across all `1,200` rows (`1,264,761.96`) includes `519,673.91` from `Cancelled` and `Returned` orders, which would substantially overstate realized sales if not separated.

---

### Insight 3: Promotional Coupon Codes Do Not Reduce Recorded `TotalPrice`
- **Supporting Statistics:** `578` orders carry `SAVE10` (`286`) or `WINTER15` (`292`), `313` carry `FREESHIP`, and `309` have no coupon (`No Coupon`); in `1,200` of `1,200` rows, `TotalPrice == round(Quantity * UnitPrice, 2)`.
- **Relevant Columns:** `CouponCode`, `Quantity`, `UnitPrice`, `TotalPrice`.
- **Evidence Source:** `reports/data_quality_report.md`, `outputs/analysis_results/categorical_summary.csv`.
- **Plain-Language Explanation:** Whether a customer used `SAVE10`, `WINTER15`, `FREESHIP`, or no coupon, `TotalPrice` is always `Quantity * UnitPrice`.
- **Why It Matters:** Without knowing whether `UnitPrice` was already discounted before recording or whether discounts are applied in a separate billing system, `TotalPrice` cannot be assumed to equal net customer payment.

---

### Insight 4: Category Volumes, Product Prices, and Monthly Order Counts Are Unusually Uniform
- **Supporting Statistics:** `Product` counts range from `156` to `181`; mean `UnitPrice` across the `7` products spans `329.61` (`Desk`) to `375.22` (`Phone`); `PaymentMethod` (`230`–`258`), `OrderStatus` (`231`–`250`), and `ReferralSource` (`222`–`259`) are nearly flat; monthly order counts average `40.0` (`27`–`53`) over `30` months with no sustained trend.
- **Relevant Columns:** `Product`, `UnitPrice`, `PaymentMethod`, `OrderStatus`, `ReferralSource`, `Date`.
- **Evidence Source:** `outputs/analysis_results/categorical_summary.csv`, `outputs/analysis_results/date_summary.csv`, `reports/pattern_analysis.md`, `outputs/charts/eda_05_totalprice_by_product_boxplot.png`, `outputs/charts/eda_06_monthly_trends.png`.
- **Plain-Language Explanation:** Every product category, payment method, referral channel, and order status occurs at roughly equal frequency, and even items like `Phone`, `Chair`, and `Laptop` have nearly identical average prices.
- **Why It Matters:** Combined with `100%` of `ShippingAddress` values ending in `"Main St"` and `487` `Cancelled`/`Pending` orders having tracking numbers, this pattern strongly suggests the dataset is synthetic or heavily anonymized rather than a raw production sample.

---

### Insight 5: Cart Size and Ordered Quantity Move Together Moderately
- **Supporting Statistics:** `Quantity` vs. `ItemsInCart` shows Pearson `r = 0.6501` and Spearman `ρ = 0.6365` (`n = 1,200`), and `ItemsInCart >= Quantity` holds for all `1,200` rows.
- **Relevant Columns:** `Quantity`, `ItemsInCart`.
- **Evidence Source:** `outputs/analysis_results/correlation_matrix.csv`, `reports/data_quality_report.md`.
- **Plain-Language Explanation:** Orders with more units of the listed product also tend to have more total items in the shopping cart, and the cart count is never smaller than `Quantity`.
- **Why It Matters:** This confirms `ItemsInCart` is structurally consistent with `Quantity` (likely total cart items including the ordered product), though correlation does not establish causation.

---

## Recommendations (Grounded Strictly in Evidence)

1. **Report Net vs. Gross Order Metrics Separately:**
   - *Basis:* `41.42%` of orders are `Cancelled` or `Returned`, and `TotalPrice` does not deduct `SAVE10`/`WINTER15`.
   - *Action:* Standardize reporting to separate `Delivered`/`Shipped` orders from `Cancelled`/`Returned`/`Pending` orders rather than aggregating all `TotalPrice` values together.
2. **Use Median and IQR Alongside Mean for Order Value Reporting:**
   - *Basis:* `TotalPrice` is right-skewed (`mean = 1,053.97`, `median = 823.62`, `IQR = 1,167.96`).
   - *Action:* Present both median/IQR and mean/std dev when summarizing order values so high-quantity orders do not distort expectations.
3. **Clarify Data Definitions Before Business Decision-Making (Missing Context Required):**
   - Before using this dataset for operational or marketing decisions, confirm with the data owner:
     1. Whether `TotalPrice` is pre-discount gross value or whether `UnitPrice` is already net of `SAVE10`/`WINTER15`.
     2. Why `Cancelled` and `Pending` orders have `TrackingNumber` values assigned.
     3. Whether the dataset is a synthetic/training sample (given `"Main St"` addresses and uniform category/price distributions) and what currency unit applies.
