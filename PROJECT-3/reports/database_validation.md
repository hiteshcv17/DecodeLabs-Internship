# Database Validation Report – DecodeLabs Project 3

## 1. Import Summary
- **Source Workbook**: `Dataset for Data Analytics.xlsx` (worksheet `Sheet1`, unmodified)
- **Target Database**: `database/decodelabs.db`
- **Target Table**: `orders`
- **Import Script**: `import_to_sqlite.py`
- **Idempotency Verified**: Re-running `import_to_sqlite.py` recreates `orders` cleanly and yields `1,200` rows with no duplicates.

---

## 2. Row Count Parity
| Check | Count | Status |
|---|---:|---|
| Source Excel (`Sheet1` data rows) | 1,200 | Verified |
| SQLite `orders` table rows | 1,200 | Match |

---

## 3. Schema Verification (`PRAGMA table_info(orders)`)
| cid | Column Name | Type | `notnull` | `pk` |
|---:|---|---|---:|---:|
| 0 | `order_id` | `TEXT` | 0 *(PK)* | 1 |
| 1 | `order_date` | `TEXT` | 1 | 0 |
| 2 | `customer_id` | `TEXT` | 1 | 0 |
| 3 | `product` | `TEXT` | 1 | 0 |
| 4 | `quantity` | `INTEGER` | 1 | 0 |
| 5 | `unit_price` | `REAL` | 1 | 0 |
| 6 | `shipping_address` | `TEXT` | 1 | 0 |
| 7 | `payment_method` | `TEXT` | 1 | 0 |
| 8 | `order_status` | `TEXT` | 1 | 0 |
| 9 | `tracking_number` | `TEXT` | 1 | 0 |
| 10 | `items_in_cart` | `INTEGER` | 1 | 0 |
| 11 | `coupon_code` | `TEXT` | 0 | 0 |
| 12 | `referral_source` | `TEXT` | 1 | 0 |
| 13 | `total_price` | `REAL` | 1 | 0 |

---

## 4. Missing Values Check
| Column | SQL `NULL` Count | Blank String Count |
|---|---:|---:|
| `order_id` | 0 | 0 |
| `order_date` | 0 | 0 |
| `customer_id` | 0 | 0 |
| `product` | 0 | 0 |
| `quantity` | 0 | 0 |
| `unit_price` | 0 | 0 |
| `shipping_address` | 0 | 0 |
| `payment_method` | 0 | 0 |
| `order_status` | 0 | 0 |
| `tracking_number` | 0 | 0 |
| `items_in_cart` | 0 | 0 |
| `coupon_code` | 309 | 0 |
| `referral_source` | 0 | 0 |
| `total_price` | 0 | 0 |

Missing `CouponCode` values (`309`) are preserved strictly as SQL `NULL`.

---

## 5. Duplicate Checks
| Check | Duplicate Groups | Status |
|---|---:|---|
| Duplicate `order_id` | 0 | Pass |
| Duplicate complete rows (excluding `order_id`) | 0 | Pass |

---

## 6. Date Range & Numeric Integrity
- **Date range (`order_date`)**: `2023-01-01` to `2025-06-30` (`671` distinct dates)
- **`quantity`**: `min = 1`, `max = 5`, `sum = 3,535` (matches Excel sum `3,535`)
- **`unit_price`**: `min = 11.39`, `max = 699.93`
- **`items_in_cart`**: `min = 1`, `max = 10`
- **`total_price`**: `min = 11.39`, `max = 3,456.40`, `sum = 1,264,761.96` (matches Excel sum `1,264,761.96`)
- **`total_price` vs `ROUND(quantity * unit_price, 2)`**:
  - `MAX(ABS(total_price - ROUND(quantity * unit_price, 2))) = 0.0`
  - Mismatches `> 0.01`: `0`
