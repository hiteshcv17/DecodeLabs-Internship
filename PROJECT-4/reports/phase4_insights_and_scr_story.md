# Phase 4 – Insight Interpretation and Data Storytelling (SCR Report)

## 1. Executive Summary
Across **1,200 recorded orders** (`3,535` units; `1,264,761.96` in recorded gross order value `TotalPrice`) spanning **January 1, 2023 to June 30, 2025**, the dataset shows **moderate, relatively even distribution across products, channels, and payment methods**, paired with two primary operational observations:
1. **High Non-Fulfillment Share:** `Cancelled` (`250` orders; `276,396.21`) and `Returned` (`247` orders; `243,277.70`) together account for **41.4% of all orders** (`497/1,200`) and **41.1% of recorded gross order value** (`519,673.91/1,264,761.96`). Only `19.25%` (`231` orders; `242,600.32`) are `Delivered`, while `19.58%` (`235`; `246,159.58`) are `Shipped` and `19.75%` (`237`; `256,328.15`) remain `Pending`.
2. **Softening H1 Recorded Demand Over Time:** While quarterly recorded gross order value peaked in `2024Q2` (`145,590.79`, `n=137`) and troughed in `2025Q1` (`103,617.61`, `n=113`), comparable first-half (`Jan–Jun`) totals declined across all three years—from `286,501.52` (`252` orders) in `2023 H1`, to `257,059.34` (`237` orders) in `2024 H1`, to `231,882.85` (`231` orders) in `2025 H1` (a `-19.1%` reduction in H1 gross order value from 2023 to 2025).

All `TotalPrice` figures represent **recorded gross order value (`Quantity × UnitPrice`) before any coupon discounts** and **not** recognized revenue.

---

## 2. Situation (Baseline Context)
- **What the Dataset Represents:** Transactional order records from [Dataset for Data Analytics.xlsx](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/Dataset%20for%20Data%20Analytics.xlsx) (prepared in [orders_prepared.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/data/orders_prepared.csv) with sensitive fields `CustomerID`, `ShippingAddress`, and `TrackingNumber` excluded).
- **Time Period Covered:** `2023-01-01` to `2025-06-30` (`30` consecutive calendar months; `10` complete quarters `2023Q1`–`2025Q2`). Note that `2025` covers **H1 only**.
- **Baseline Metrics (`n = 1,200` unique orders):**
  - **Total Units Ordered (`SUM(Quantity)`):** `3,535` units (`1–5` units per order).
  - **Total Recorded Gross Order Value (`SUM(TotalPrice)`):** `1,264,761.96` (mean `1,053.97`, median `823.62`).
  - **Catalog & Channel Scope:** `7` products (`Chair`, `Printer`, `Laptop`, `Tablet`, `Monitor`, `Desk`, `Phone`), `5` referral sources (`Instagram`, `Email`, `Google`, `Facebook`, `Referral`), `5` payment methods (`Online`, `Cash`, `Credit Card`, `Debit Card`, `Gift Card`), and `5` order statuses (`Cancelled`, `Returned`, `Pending`, `Shipped`, `Delivered`).

---

## 3. Complication (Verified Patterns & Differences)
1. **Nearly Half of Recorded Gross Order Value Is Cancelled or Returned:** In [order_status_breakdown.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/order_status_breakdown.png), `Cancelled` (`250` orders, `20.8%`) and `Returned` (`247` orders, `20.6%`) outnumber `Delivered` (`231` orders, `19.2%`) and `Shipped` (`235` orders, `19.6%`). Reporting aggregate `TotalPrice` (`1,264,761.96`) without status segmentation would substantially overstate fulfilled order volume.
2. **First-Half Order Value Has Declined Across 2023–2025:** In [quarterly_order_trend.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/quarterly_order_trend.png), quarterly gross order value fluctuates between `145,590.79` (`2024Q2`, `n=137`) and `103,617.61` (`2025Q1`, `n=113`), with a rebound to `128,265.24` (`n=118`) in `2025Q2`. Comparing equivalent `Jan–Jun` windows shows H1 order value stepping down each year (`286,501.52` in `2023 H1` → `257,059.34` in `2024 H1` → `231,882.85` in `2025 H1`).
3. **Product, Channel, and Payment Differences Are Modest and Descriptive:**
   - Across products ([product_performance_status_mix.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/product_performance_status_mix.png)), `Chair` (`195,620.11`, `178` orders, `562` units) and `Printer` (`195,612.61`, `181` orders, `542` units) lead, while `Phone` trails (`151,722.39`, `156` orders, `411` units)—a `22.4%` gap from top to bottom. Every product exhibits substantial `Cancelled` and `Returned` segments.
   - Across referral sources ([referral_source_performance.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/referral_source_performance.png)), `Instagram` (`275,285.45`, `21.8%` of value, `n=259`) leads `Referral` (`226,815.58`, `17.9%`, `n=222`), a `3.8` percentage-point spread.
   - Across payment methods ([payment_method_aov.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/payment_method_aov.png)), `Credit Card` shows the highest average recorded order value (`1,127.55`, `n=234`) vs. `Debit Card` (`1,001.56`, `n=232`), a `+12.6%` difference, while `Online` has the highest order count (`n=258`, AOV `1,017.22`).

---

## 4. Resolution (Evidence-Grounded Next Steps)

### What the Data Proves
- `TotalPrice` equals `Quantity × UnitPrice` on 100% of rows (`1,200/1,200`) and does **not** deduct coupon discounts or reflect order cancellation/return adjustments.
- `41.4%` of recorded orders (`497/1,200`) are `Cancelled` or `Returned`, and `19.8%` (`237/1,200`) are `Pending`.
- Comparable H1 (`Jan–Jun`) recorded gross order value is lower in `2025 H1` (`231,882.85`) than in `2024 H1` (`257,059.34`) and `2023 H1` (`286,501.52`).

### What the Data Suggests (Descriptive Only)
- Operational/fulfillment friction (cancellations, returns, and pending backlog) is a larger visible factor in the dataset than concentration in any single product or marketing channel, because products (`151.7k–195.6k`), channels (`226.8k–275.3k`), and payment methods (`230–258` orders) are all fairly evenly distributed.
- `Chair` and `Printer` represent the largest gross order value pools, while `Instagram` and `Email` account for the largest referral shares (`42.5%` combined).

### What Requires Additional Information to Confirm
- **Financial Recognition Rules:** Whether `Pending`, `Shipped`, or `Returned` orders yield partial/net revenue, restocking fees, or full refunds.
- **Root Causes of Cancellations & Returns:** Reason codes (e.g., stockouts, shipping delays, product defects, customer remorse) are absent from the dataset.
- **Marketing & Product Economics:** Channel ad spend/CAC, product COGS/margins, and actual net discount amounts for `SAVE10`, `WINTER15`, and `FREESHIP`.

---

## 5. Key Findings by Validated Chart (With Action Titles & "So What?")

### Chart 1: *Cancelled & Returned Orders Account for 41.4% (497 of 1,200) of All Recorded Orders*
- **Source:** [order_status_breakdown.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/order_status_breakdown.png) (`2023-01-01` to `2025-06-30`, denominator = `1,200` orders / `1,264,761.96`).
- **Supporting Numbers:** `Cancelled`: `250` (`20.8%`, `276,396.21`); `Returned`: `247` (`20.6%`, `243,277.70`); `Pending`: `237` (`19.8%`, `256,328.15`); `Shipped`: `235` (`19.6%`, `246,159.58`); `Delivered`: `231` (`19.2%`, `242,600.32`).
- **So What?:** Decision-makers cannot use gross `TotalPrice` as a revenue proxy. Auditing cancellation/return drivers and clearing `Pending` orders is critical before forecasting realized sales.
- **Limitation:** No cancellation/return reason codes or refund accounting rules are present.

### Chart 2: *Quarterly Recorded Order Value Peaked in 2024Q2 (145,591) and Troughed in 2025Q1 (103,618)*
- **Source:** [quarterly_order_trend.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/quarterly_order_trend.png) (`2023Q1`–`2025Q2`, `10` quarters, `0` missing quarters).
- **Supporting Numbers:** Peak `2024Q2`: `145,590.79` (`n=137`); Trough `2025Q1`: `103,617.61` (`n=113`); Latest `2025Q2`: `128,265.24` (`n=118`). Comparable H1 totals: `286,501.52` (`2023 H1`), `257,059.34` (`2024 H1`), `231,882.85` (`2025 H1`).
- **So What?:** Helps leadership separate normal quarter-to-quarter noise from the multi-year H1 softening (`-19.1%` from `2023 H1` to `2025 H1`) and plan second-half demand reviews.
- **Limitation:** `2025` contains `Q1–Q2` only; descriptive trend does not identify macro or seasonal causes.

### Chart 3: *Chair (195,620) and Printer Lead Recorded Gross Order Value; Phone Trails (151,722)*
- **Source:** [product_performance_status_mix.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/product_performance_status_mix.png) (`2023-01-01` to `2025-06-30`, `n=1,200`).
- **Supporting Numbers:** `Chair` (`195,620.11`, `178` orders, `562` units), `Printer` (`195,612.61`, `181`, `542`), `Laptop` (`192,126.56`, `173`, `535`), `Tablet` (`186,568.95`, `179`, `497`), `Monitor` (`175,651.41`, `163`, `480`), `Desk` (`167,459.93`, `170`, `508`), `Phone` (`151,722.39`, `156`, `411`).
- **So What?:** Shows where gross order volume is concentrated while reminding product managers that every SKU carries substantial `Cancelled` and `Returned` exposure.
- **Limitation:** No COGS, margin, or defect-rate data; status mix differences are descriptive, not causal.

### Chart 4: *Instagram Drives the Highest Recorded Order Value (275,285), Ahead of Referral (226,816)*
- **Source:** [referral_source_performance.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/referral_source_performance.png) (`2023-01-01` to `2025-06-30`, denominator = `1,264,761.96`).
- **Supporting Numbers:** `Instagram`: `275,285.45` (`21.8%`, `n=259`); `Email`: `261,808.55` (`20.7%`, `n=250`); `Google`: `250,441.48` (`19.8%`, `n=241`); `Facebook`: `250,410.90` (`19.8%`, `n=228`); `Referral`: `226,815.58` (`17.9%`, `n=222`).
- **So What?:** Indicates balanced multi-channel acquisition rather than over-reliance on one source, with `Instagram` and `Email` leading gross volume.
- **Limitation:** Without ad spend or customer acquisition cost (CAC), channel profitability/ROI cannot be determined.

### Chart 5: *Credit Card Shows the Highest Average Recorded Order Value (1,127.55) vs. Debit Card (1,001.56)*
- **Source:** [payment_method_aov.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/payment_method_aov.png) (`2023-01-01` to `2025-06-30`, `n=1,200`).
- **Supporting Numbers:** `Credit Card`: `1,127.55` (`n=234`, total `263,847.63`); `Gift Card`: `1,070.97` (`n=230`, `246,323.92`); `Cash`: `1,056.04` (`n=246`, `259,786.29`); `Online`: `1,017.22` (`n=258`, `262,442.94`); `Debit Card`: `1,001.56` (`n=232`, `232,361.18`).
- **So What?:** `Credit Card` orders average `125.99` more in recorded gross value than `Debit Card` orders, though `Online` leads in transaction count (`258`).
- **Limitation:** Descriptive association only; does not prove payment method causes higher basket size.

---

## 6. Overall Limitations
1. **No Recognized Revenue or Margin Data:** `TotalPrice` is gross (`Quantity × UnitPrice`), pre-discount, and unadjusted for cancellations/returns.
2. **No Causation:** All findings are observational/descriptive.
3. **Partial-Year 2025:** Only `Jan–Jun 2025` is present.
4. **Low Repeat-Customer Density:** Only `11` of `1,189` customers placed `2` orders, preventing cohort retention analysis.

---

## 7. Recommended Next Steps
1. **Define Revenue Recognition & Cancellation Reason Tracking:** Join `OrderID` to financial settlement/refund tables and capture structured cancellation/return reasons.
2. **Investigate the H1 Demand Decline:** Review `2023 H1` vs. `2025 H1` pricing, inventory availability, and marketing spend to determine why H1 gross order value fell `19.1%`.
3. **Add Cost & Discount Tables:** Incorporate actual coupon discount amounts (`SAVE10`, `WINTER15`, `FREESHIP`) and product margins before reallocating channel or product budgets.
