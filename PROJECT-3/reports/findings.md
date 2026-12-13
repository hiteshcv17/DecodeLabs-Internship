# Verified Analytical Findings – DecodeLabs Project 3

All findings below are derived directly from executed SQL queries against `database/decodelabs.db` (`orders`, `1,200` rows, `2023-01-01` to `2025-06-30`). No causal claims are inferred from observational comparisons, and sensitive identifiers (`shipping_address`, `tracking_number`, `customer_id`) are omitted.

---

## Finding 1: High Proportion of Non-Delivered Orders
- **Analytical Question**: How are orders distributed across `order_status`, and how much recorded `total_price` is `Delivered` versus non-delivered?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A1`, `A2`)
- **Actual Verified Result**:
  - Total orders: `1,200` (`1,264,761.96` recorded gross `total_price`, `3,535` units).
  - `Cancelled`: `250` orders (`20.83%`), `276,396.21`
  - `Returned`: `247` orders (`20.58%`), `243,277.70`
  - `Pending`: `237` orders (`19.75%`), `256,328.15`
  - `Shipped`: `235` orders (`19.58%`), `246,159.58`
  - `Delivered`: `231` orders (`19.25%`), `242,600.32`
- **What the Result Means**: Only `19.25%` of orders (`242,600.32`, or `19.18%` of recorded gross `total_price`) are marked `Delivered`, whereas `41.42%` (`497` orders, `519,673.91`) are `Cancelled` or `Returned`. Summing `total_price` across all rows measures gross recorded order value, not realized revenue.
- **Limitation**: The dataset does not record cancellation/return reasons, refund amounts, or whether `Pending`/`Shipped` orders later transitioned to `Delivered`.

---

## Finding 2: Product Performance Differs Between Gross Value and Delivered Value
- **Analytical Question**: Which products contribute the largest share of recorded `total_price`, and how does their `Delivered` value compare?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A3`, `A4`); `sql/05_advanced_analysis.sql` (`B1`, `B2`)
- **Actual Verified Result**:
  - Top gross recorded `total_price`: `Chair` (`195,620.11`, `15.47%`, `562` units) and `Printer` (`195,612.61`, `15.47%`, `542` units), followed by `Laptop` (`192,126.56`, `15.19%`).
  - Top `Delivered` `total_price`: `Laptop` (`40,714.43`) and `Phone` (`40,345.41`), while `Desk` has the lowest `Delivered` value (`24,225.78` vs `68,419.18` `Cancelled`/`Returned`).
  - `5` products (`Chair`, `Printer`, `Laptop`, `Tablet`, `Desk`) exceed the per-product average quantity (`505.0`) or average recorded `total_price` (`180,680.28`); `Monitor` (`480` units, `175,651.41`) and `Phone` (`411` units, `151,722.39`) fall below both averages.
- **What the Result Means**: Gross order ranking differs from `Delivered` value ranking; `Phone` has the lowest gross volume (`12.00%`) yet ranks second in `Delivered` value (`40,345.41`).
- **Limitation**: Unit cost, profit margin, and product category hierarchies are not present in the workbook, so profitability cannot be evaluated.

---

## Finding 3: Referral Source Volume vs. Fulfillment Rates
- **Analytical Question**: Which referral sources account for the highest proportion of orders, and how do their `Delivered` rates compare?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A7`); `sql/05_advanced_analysis.sql` (`B3`)
- **Actual Verified Result**:
  - `Instagram`: `259` orders (`21.58%`), `275,285.45` recorded value, `20.08%` `Delivered` rate (`52` orders), `37.07%` `Cancelled`/`Returned` rate.
  - `Email`: `250` orders (`20.83%`), `261,808.55`, `24.00%` `Delivered` rate (`60` orders).
  - `Google`: `241` orders (`20.08%`), `250,441.48`, `18.26%` `Delivered` rate.
  - `Facebook`: `228` orders (`19.00%`), `250,410.90`, `18.42%` `Delivered` rate.
  - `Referral`: `222` orders (`18.50%`), `226,815.58`, `14.86%` `Delivered` rate.
- **What the Result Means**: Order volume is distributed fairly evenly across all five channels (`18.50%`–`21.58%`), with `Instagram` leading in volume and `Email` showing the highest observed `Delivered` percentage (`24.00%`).
- **Limitation**: These are observational percentages; the data does not establish that any referral channel causes higher or lower delivery rates, and marketing spend per channel is absent.

---

## Finding 4: Payment Method Distribution and Order-Value Tiers
- **Analytical Question**: Which payment methods have the highest average recorded `total_price`, and how do orders distribute across value tiers?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A5`); `sql/05_advanced_analysis.sql` (`B4`)
- **Actual Verified Result**:
  - `Online` has the most orders (`258`, `21.50%`), followed by `Cash` (`246`), `Credit Card` (`234`), `Debit Card` (`232`), and `Gift Card` (`230`).
  - `Credit Card` has the highest average recorded `total_price` (`1,127.55`), highest gross total (`263,847.63`), and most high-tier (`>= 1,500`) orders (`73`).
  - `Debit Card` has the lowest average recorded `total_price` (`1,001.56`) and fewest high-tier orders (`56`).
- **What the Result Means**: Payment method usage is balanced across all five options (`19.17%`–`21.50%`), with `Credit Card` orders skewing slightly higher in recorded order value.
- **Limitation**: Processing fees, chargeback rates, and split-payment details are not included in the dataset.

---

## Finding 5: Low Repeat-Customer Incidence
- **Analytical Question**: How many customers placed multiple orders, and how does their order profile compare to single-order customers?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A1`, `A6`); `sql/05_advanced_analysis.sql` (`B5`)
- **Actual Verified Result**:
  - `1,189` distinct `customer_id`s across `1,200` orders.
  - `11` repeat customers placed exactly `2` orders each (`22` total orders, `19,535.78` recorded value, average `887.99`, `2` `Delivered` orders).
  - `1,178` single-order customers averaged `1,057.07` (`229` `Delivered` orders).
- **What the Result Means**: `99.07%` of customers appear only once in the 30-month window (`11` repeat customers, none with 3+ orders).
- **Limitation**: With only `22` repeat-customer orders, subgroup averages and delivery counts are too small to generalize customer-retention patterns.

---

## Finding 6: Coupon Usage and Unapplied Discounts in `total_price`
- **Analytical Question**: How are `coupon_code` values (including `NULL`) distributed, and does `total_price` reflect coupon discounts?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A8`); `sql/05_advanced_analysis.sql` (`B6`); Phase 2 validation (`database_validation.md`)
- **Actual Verified Result**:
  - `FREESHIP`: `313` orders (`26.08%`, avg `1,070.41`, `19.49%` `Delivered`)
  - `No Coupon (NULL)`: `309` orders (`25.75%`, avg `1,043.37`, `16.83%` `Delivered`, `5.56` avg items in cart)
  - `WINTER15`: `292` orders (`24.33%`, avg `1,035.90`, `18.84%` `Delivered`)
  - `SAVE10`: `286` orders (`23.83%`, avg `1,065.87`, `22.03%` `Delivered`, `36.71%` `Cancelled`/`Returned`)
  - Validation check: `total_price = ROUND(quantity * unit_price, 2)` for all `1,200` rows (`0` exceptions).
- **What the Result Means**: Roughly three-quarters (`74.25%`) of orders carry a coupon code, but `total_price` is strictly `quantity * unit_price` without any percentage deduction for `SAVE10` or `WINTER15`.
- **Limitation**: Because `total_price` is pre-discount (or discounts are not recorded), net post-coupon revenue cannot be computed from the workbook.

---

## Finding 7: Monthly and Quarterly Volume Fluctuations
- **Analytical Question**: How do order counts and recorded `total_price` vary across months and quarters from `2023-01` to `2025-06`?
- **SQL Query Reference**: `sql/04_aggregations.sql` (`A9`, `A10`); `sql/05_advanced_analysis.sql` (`B7`)
- **Actual Verified Result**:
  - `10` months reached `>= 45` orders, led by `2024-06` (`53` orders, `68,068.54`) and `2023-08` (`51` orders, `54,352.14`); lowest month was `2023-09` (`29` orders, `29,526.67`).
  - Quarterly peak: `2024-Q2` (`137` orders, `11.42%` of orders, `145,590.79` or `11.51%` of recorded value, `32,344.45` `Delivered`).
  - Quarterly low: `2025-Q1` (`113` orders, `103,617.61` or `8.19%` of recorded value, `11,651.55` `Delivered`).
- **What the Result Means**: Order volume fluctuates month-to-month (`29` to `53` orders/month) without a monotonic upward or downward trend across the 30-month window.
- **Limitation**: `2025` covers only `Q1` and `Q2` (`Jan`–`Jun`), so full-year `2025` totals cannot be compared directly with `2023` or `2024`.
