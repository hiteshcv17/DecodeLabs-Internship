# Phase 2 – Business Questions and Visualization Plan

## 1. Evaluation of Candidate Analytical Topics

Using [orders_prepared.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/data/orders_prepared.csv) (1,200 orders, `2023-01-01` to `2025-06-30`) and the Phase 0/Phase 1 reports, all seven candidate topics were evaluated:

| Candidate Topic | Verdict | Rationale Based on Actual Data |
|---|---|---|
| **1. Order status distribution** | **Approved (High)** | Essential context: `Cancelled` (250) and `Returned` (247) represent 41.42% of orders (`519,673.91` in recorded `TotalPrice`). Every value metric must be interpreted alongside order outcomes. |
| **2. Order activity over time** | **Approved (High)** | All 30 consecutive months (`2023-01` to `2025-06`) have 27–53 orders/month (`10` complete quarters `2023Q1`–`2025Q2`), supporting reliable quarterly/monthly trend analysis (noting 2025 is H1-only). |
| **3. Product performance** | **Approved (High)** | 7 distinct products (`156–181` orders each) show clear spread in recorded gross order value (`151,722.39` for `Phone` to `195,620.11` for `Chair`) and units (`411` to `562`). |
| **4. Referral source performance** | **Approved (Medium)** | 5 complete channels (`222–259` orders each) with spread in recorded gross order value (`226,815.58` for `Referral` to `275,285.45` for `Instagram`). Descriptive only. |
| **5. Payment method distribution** | **Approved (Medium)** | 5 complete methods (`230–258` orders each) with variation in average recorded order value (`1,001.56` for `Debit Card` to `1,127.55` for `Credit Card`). |
| **6. Quantity vs. recorded order value** | **Rejected** | `TotalPrice` equals `Quantity × UnitPrice` deterministically, and `Quantity` has only 5 discrete integer values (`1–5`) with nearly flat mean `UnitPrice` (`345–367`). A scatter plot would only display 5 vertical stripes of a mathematical identity rather than a behavioral insight. |
| **7. Coupon usage patterns** | **Deferred / Low** | `TotalPrice` is pre-discount (`Quantity × UnitPrice` even for `SAVE10`/`WINTER15`), so discount impact cannot be measured. Pending approval to label 309 `NaN`s as `"No Coupon"`, group counts are also nearly flat (`286–313` orders). |

---

## 2. Explicit Metric Definitions & Rules

To prevent misinterpretation, all Phase 3/4 outputs will strictly enforce these definitions:
- **Number of Orders:** `COUNT(OrderID)` — each row is one unique order.
- **Total Quantity (Units Ordered):** `SUM(Quantity)` — total physical units across orders.
- **Recorded Gross Order Value (`TotalPrice`):** `SUM(TotalPrice)` — gross item value (`Quantity × UnitPrice`) before any coupon discounts and **not** recognized revenue.
- **Average Recorded Order Value (AOV):** `SUM(TotalPrice) / COUNT(OrderID)` — clearly labeled with its denominator (all orders in the segment, regardless of `OrderStatus`, unless explicitly segmented).
- **Order Status Counts:** `COUNT(OrderID)` and `SUM(TotalPrice)` reported **separately** for `Cancelled`, `Returned`, `Pending`, `Shipped`, and `Delivered` without combining them into an assumed financial revenue figure.

---

## 3. Prioritized Business Questions & Chart Plan (5 Charts)

| Priority | Question | Metric & Exact Definition | Required Columns | Proposed Chart & Justification | Business Relevance | Data Limitations & Misinterpretations to Avoid |
|---|---|---|---|---|---|---|
| **1 (High)** | **Q1:** How are the 1,200 recorded orders and their recorded gross order value distributed across order statuses? | `COUNT(OrderID)` and `SUM(TotalPrice)` per `OrderStatus` | `OrderStatus`, `OrderID`, `TotalPrice` | **Ranked Horizontal Bar Chart** (zero-based axis, direct labels). Clearly compares exact counts and gross value across 5 categories; avoids pie chart clutter. | Establishes the core business complication: over 41% of orders are `Cancelled` or `Returned`. | Do **not** label `Delivered + Shipped` as net profit or `Cancelled + Returned` as exact financial loss without accounting rules. |
| **1 (High)** | **Q2:** How have order volume and recorded gross order value trended over the 10 quarters (`2023Q1`–`2025Q2`)? | Quarterly `COUNT(OrderID)` and `SUM(TotalPrice)` | `OrderQuarter`, `OrderID`, `TotalPrice` | **Line Chart** over `OrderQuarter` (zero-based y-axis, direct endpoint/peak labels). Best for showing continuous chronological trajectory. | Identifies whether recorded demand is growing, flat, or softening over time. | `2025` has only `Q1–Q2`; do **not** compare 2025 H1 totals directly to full-year 2023/2024 totals. |
| **1 (High)** | **Q3:** Which products lead in recorded gross order value, and how does order status composition compare across products? | `SUM(TotalPrice)` and `COUNT(OrderID)` by `Product` and `OrderStatus` | `Product`, `OrderStatus`, `TotalPrice`, `Quantity` | **Stacked Horizontal Bar Chart** (ranked by total `TotalPrice`, zero-based axis). Shows both total product scale and fulfillment vs. cancellation/return composition. | Helps prioritize product focus by separating high-volume items from high-return/cancellation exposure. | Differences in `OrderStatus` by product are descriptive, not causal. |
| **2 (Medium)** | **Q4:** How do referral sources compare in driving order volume and recorded gross order value? | `COUNT(OrderID)` and `SUM(TotalPrice)` per `ReferralSource` | `ReferralSource`, `OrderID`, `TotalPrice` | **Ranked Horizontal Bar Chart** (zero-based axis, direct labels). Ideal for comparing 5 unordered acquisition channels. | Shows which marketing/referral channels account for the largest share of recorded demand. | No ad-spend or CAC data exists; higher volume does **not** imply higher ROI or causality. |
| **2 (Medium)** | **Q5:** How do payment methods compare in order volume and average recorded order value? | `COUNT(OrderID)` and `AOV = SUM(TotalPrice) / COUNT(OrderID)` per `PaymentMethod` | `PaymentMethod`, `OrderID`, `TotalPrice` | **Ranked Horizontal Bar Chart** (zero-based axis, direct labels). Clearly contrasts AOV and order counts across 5 payment types. | Highlights whether certain payment methods are associated with higher-ticket orders. | Descriptive association only; does not prove payment method causes higher basket size. |

---

## 4. Next Step (Awaiting Approval)
Please review and approve:
1. The **5 prioritized business questions and chart types** above (and the rejection/deferral of Topics 6 and 7).
2. The **metric definitions** (reporting `TotalPrice` strictly as recorded gross order value, segmented by `OrderStatus`).

Upon approval, I will proceed to **Phase 3 (Visualization Generation)** using Python (`matplotlib`/`seaborn`) with zero-based axes, direct labels, minimal chartjunk, restrained colorblind-safe palettes, and action titles.
