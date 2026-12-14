# Phase 3 – Visualization Validation Report

## 1. Script & Output Overview
- **Chart-Generation Script:** [generate_charts.py](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/src/generate_charts.py)
- **Source Dataset:** [orders_prepared.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/data/orders_prepared.csv) (`n = 1,200` orders, `2023-01-01` to `2025-06-30`; sensitive columns excluded).
- **Output Directory:** `outputs/charts/` (5 approved PNG charts generated).

---

## 2. Chart-by-Chart Validation

| Chart Filename | Source Metric & Calculation | Verified Summary Values | Visual & Technical Checks | Limitations |
|---|---|---|---|---|
| [order_status_breakdown.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/order_status_breakdown.png) (`131.4 KB`) | `COUNT(OrderID)` and `SUM(TotalPrice)` grouped by `OrderStatus`; share denominator = `1,200` orders | `Cancelled`: `250` (`20.83%`, `276,396.21`); `Returned`: `247` (`20.58%`, `243,277.70`); `Pending`: `237` (`19.75%`, `256,328.15`); `Shipped`: `235` (`19.58%`, `246,159.58`); `Delivered`: `231` (`19.25%`, `242,600.32`) | Zero-based x-axis; direct labels; `Cancelled` & `Returned` highlighted in accent red; no clipped text; no PII | Does not assign financial recognition rules to statuses |
| [quarterly_order_trend.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/quarterly_order_trend.png) (`184.6 KB`) | `SUM(TotalPrice)` and `COUNT(OrderID)` grouped by `OrderQuarter` (`2023Q1`–`2025Q2`, reindexed with `0` fill for missing quarters—none occurred) | `2023Q1`: `145,412.78` (`127`); `2023Q2`: `141,088.74` (`125`); `2023Q3`: `126,699.47` (`124`); `2023Q4`: `139,442.25` (`134`); `2024Q1`: `111,468.55` (`100`); `2024Q2`: `145,590.79` (`137`); `2024Q3`: `114,750.03` (`115`); `2024Q4`: `108,426.50` (`107`); `2025Q1`: `103,617.61` (`113`); `2025Q2`: `128,265.24` (`118`) | Zero-based y-axis; chronological quarter order; direct point labels; peak (`2024Q2`) and trough (`2025Q1`) highlighted; no clipped text | `2025` covers `Q1–Q2` only; descriptive trend without causal attribution |
| [product_performance_status_mix.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/product_performance_status_mix.png) (`197.3 KB`) | `SUM(TotalPrice)` pivoted by `Product` × `OrderStatus`, plus `COUNT(OrderID)` and `SUM(Quantity)` per `Product` | `Chair`: `195,620.11` (`178` orders, `562` units); `Printer`: `195,612.61` (`181`, `542`); `Laptop`: `192,126.56` (`173`, `535`); `Tablet`: `186,568.95` (`179`, `497`); `Monitor`: `175,651.41` (`163`, `480`); `Desk`: `167,459.93` (`170`, `508`); `Phone`: `151,722.39` (`156`, `411`) | Zero-based x-axis; ranked descending; colorblind-safe Okabe-Ito palette **plus** hatch patterns so color is not the sole differentiator; direct total labels | Product-level status differences are descriptive, not causal; no margin/cost data |
| [referral_source_performance.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/referral_source_performance.png) (`124.6 KB`) | `SUM(TotalPrice)` and `COUNT(OrderID)` grouped by `ReferralSource`; share denominator = `1,264,761.96` | `Instagram`: `275,285.45` (`21.77%`, `259`); `Email`: `261,808.55` (`20.70%`, `250`); `Google`: `250,441.48` (`19.80%`, `241`); `Facebook`: `250,410.90` (`19.80%`, `228`); `Referral`: `226,815.58` (`17.93%`, `222`) | Zero-based x-axis; ranked descending; single accent color on `Instagram`; direct labels; no PII | No marketing spend or CAC data; cannot evaluate ROI or causation |
| [payment_method_aov.png](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/charts/payment_method_aov.png) (`136.5 KB`) | `AOV = SUM(TotalPrice) / COUNT(OrderID)` grouped by `PaymentMethod` across all `1,200` orders | `Credit Card`: `1,127.55` (`n=234`, `263,847.63`); `Gift Card`: `1,070.97` (`n=230`, `246,323.92`); `Cash`: `1,056.04` (`n=246`, `259,786.29`); `Online`: `1,017.22` (`n=258`, `262,442.94`); `Debit Card`: `1,001.56` (`n=232`, `232,361.18`) | Zero-based x-axis; ranked descending; single accent color on `Credit Card`; direct labels with `n` and total; no PII | Descriptive association only; does not prove payment method causes order size |

---

## 3. Overall Validation Checklist
- [x] All 5 charts generated directly from `data/orders_prepared.csv` using Python, Pandas, and Matplotlib.
- [x] Every plotted value verified against printed summary tables.
- [x] All bar chart axes and the quarterly line chart y-axis start at zero.
- [x] Direct labels, action titles, units, denominators, and wrapped two-line footnotes verified on rendered PNGs.
- [x] No personal or sensitive information (`CustomerID`, `ShippingAddress`, `TrackingNumber`) appears in any chart or label.
- [x] All 5 PNG files exist, are non-empty (`124.6 KB`–`197.3 KB`), and visually inspected without clipping or overlapping text.
