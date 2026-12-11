# Dataset Overview — Phase 1: Discovery and Understanding

## 1. File & Workbook Metadata
- **Filename:** `Dataset for Data Analytics.xlsx`
- **Format:** Excel Workbook (`.xlsx`)
- **Sheets (1):** `Sheet1`
- **Loaded Sheet:** `Sheet1`
- **Total Rows:** `1200`
- **Total Columns:** `14`
- **Memory Usage (deep):** `220,240` bytes (`215.08` KB)

## 2. Column Name Integrity Check
- No duplicate column names, leading/trailing whitespace, or special-character issues detected.

## 3. Column Classification (Based on Observed Values)
- **Identifier:** `OrderID`, `CustomerID`, `TrackingNumber`
- **Date / Time:** `Date`
- **Numerical:** `Quantity`, `UnitPrice`, `ItemsInCart`, `TotalPrice`
- **Categorical:** `Product`, `PaymentMethod`, `OrderStatus`, `CouponCode`, `ReferralSource`
- **Text / Free-form:** `ShippingAddress`

## 4. Data Dictionary

| column_name | data_type | non_null_count | missing_count | unique_count | possible_meaning |
| --- | --- | --- | --- | --- | --- |
| OrderID | str | 1200 | 0 | 1200 | Unique order identifier (format ORD######; 1,200 unique values). |
| Date | datetime64[us] | 1200 | 0 | 671 | Order date (2023-01-01 to 2025-06-30). |
| CustomerID | str | 1200 | 0 | 1189 | Customer identifier (format C#####; 1,189 unique values). |
| Product | str | 1200 | 0 | 7 | Purchased product category (7 distinct item types). |
| Quantity | int64 | 1200 | 0 | 5 | Number of units ordered for the product (integer 1 to 5). |
| UnitPrice | float64 | 1200 | 0 | 1193 | Price per unit of the product (float; varies per order). |
| ShippingAddress | str | 1200 | 0 | 655 | Street address for shipping (all values end with 'Main St'). |
| PaymentMethod | str | 1200 | 0 | 5 | Payment method used for the order (5 categories). |
| OrderStatus | str | 1200 | 0 | 5 | Current status of the order (5 categories, e.g., Shipped, Cancelled). |
| TrackingNumber | str | 1200 | 0 | 1200 | Unique shipment tracking identifier (format TRK########). |
| ItemsInCart | int64 | 1200 | 0 | 10 | Total items in shopping cart (integer 1 to 10; always >= Quantity). |
| CouponCode | str | 891 | 309 | 3 | Promotional coupon code applied (3 codes; 309 missing values). |
| ReferralSource | str | 1200 | 0 | 5 | Marketing or referral channel (5 categories). |
| TotalPrice | float64 | 1200 | 0 | 1195 | Order total amount (equals Quantity * UnitPrice for all 1,200 rows). |

## 5. Sample Records (First 5 Rows)

| OrderID | Date | CustomerID | Product | Quantity | UnitPrice | ShippingAddress | PaymentMethod | OrderStatus | TrackingNumber | ItemsInCart | CouponCode | ReferralSource | TotalPrice |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ORD200000 | 2023-01-04 00:00:00 | C72649 | Monitor | 5 | 570.62 | 928 Main St | Debit Card | Shipped | TRK37947903 | 7 | SAVE10 | Instagram | 2853.1 |
| ORD200001 | 2024-08-23 00:00:00 | C75739 | Phone | 2 | 151.35 | 823 Main St | Online | Shipped | TRK91186779 | 3 | SAVE10 | Referral | 302.7 |
| ORD200002 | 2024-02-27 00:00:00 | C81728 | Tablet | 5 | 550.68 | 512 Main St | Credit Card | Cancelled | TRK42903982 | 8 | FREESHIP | Email | 2753.4 |
| ORD200003 | 2023-10-15 00:00:00 | C33540 | Chair | 1 | 273.19 | 275 Main St | Debit Card | Returned | TRK62788070 | 5 | SAVE10 | Facebook | 273.19 |
| ORD200004 | 2025-05-08 00:00:00 | C81840 | Printer | 4 | 626.01 | 668 Main St | Online | Delivered | TRK29241424 | 8 | SAVE10 | Email | 2504.04 |

## 6. Categorical Value Frequencies

### `Product`

| Value | Count | Percentage |
| --- | --- | --- |
| Printer | 181 | 15.08% |
| Tablet | 179 | 14.92% |
| Chair | 178 | 14.83% |
| Laptop | 173 | 14.42% |
| Desk | 170 | 14.17% |
| Monitor | 163 | 13.58% |
| Phone | 156 | 13.00% |

### `PaymentMethod`

| Value | Count | Percentage |
| --- | --- | --- |
| Online | 258 | 21.50% |
| Cash | 246 | 20.50% |
| Credit Card | 234 | 19.50% |
| Debit Card | 232 | 19.33% |
| Gift Card | 230 | 19.17% |

### `OrderStatus`

| Value | Count | Percentage |
| --- | --- | --- |
| Cancelled | 250 | 20.83% |
| Returned | 247 | 20.58% |
| Pending | 237 | 19.75% |
| Shipped | 235 | 19.58% |
| Delivered | 231 | 19.25% |

### `CouponCode`

| Value | Count | Percentage |
| --- | --- | --- |
| FREESHIP | 313 | 26.08% |
| (Missing / NaN) | 309 | 25.75% |
| WINTER15 | 292 | 24.33% |
| SAVE10 | 286 | 23.83% |

### `ReferralSource`

| Value | Count | Percentage |
| --- | --- | --- |
| Instagram | 259 | 21.58% |
| Email | 250 | 20.83% |
| Google | 241 | 20.08% |
| Facebook | 228 | 19.00% |
| Referral | 222 | 18.50% |

## 7. Potential Data-Quality Concerns & Ambiguities
- **Missing `CouponCode` values:** `309` rows (`25.75%`) have `NaN` in `CouponCode`. Needs confirmation whether `NaN` means no coupon was applied.
- **Coupon codes vs. `TotalPrice`:** `TotalPrice` equals `round(Quantity * UnitPrice, 2)` in `1200` of `1200` rows, meaning `SAVE10`, `WINTER15`, and `FREESHIP` are not subtracted from `TotalPrice` (or `UnitPrice` is already net).
- **Synthetic-looking `ShippingAddress`:** All `1200` of `1200` records end with `Main St` (e.g., `928 Main St`).
- **Tracking numbers on non-shipped orders:** `250` `Cancelled` orders and `237` `Pending` orders still have a non-null unique `TrackingNumber`.
- **Variable `UnitPrice` per `Product`:** There are `1,193` unique `UnitPrice` values across only `7` distinct `Product` categories (ranging from `11.39` to `699.93`).
- **High cancellation/return rate:** `250` `Cancelled` + `247` `Returned` = `497` orders (`41.42%` of all rows), which may affect revenue calculations depending on business rules.
