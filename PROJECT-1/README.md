# DecodeLabs – Data Analytics Project 1: Data Cleaning and Preparation

[![Python](https://img.shields.io/badge/Python-3.14.3-blue.svg)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-28%20Passed-brightgreen.svg)]()
[![Data-Quality](https://img.shields.io/badge/Quality-100%25%20Verified-success.svg)]()
[![Status](https://img.shields.io/badge/Status-Submission%20Ready-green.svg)]()

Industrial training project developed for **DecodeLabs Data Analytics Project 1**. This project implements an enterprise-grade, reproducible data cleaning, auditing, and quality assurance pipeline for e-commerce transaction data.

---

## 1. Project Overview

Raw data extracted from enterprise e-commerce databases frequently suffers from incomplete promotional tracking, inconsistent date serializations, invisible whitespace, and data type ambiguities. 

This project establishes a modular Python data engineering pipeline that cleans, standardizes, and validates transaction records according to rigorous industrial standards without arbitrary data deletion or artificial statistic fabrication.

### Key Highlights
- **100% Record Preservation:** Exactly 1,200 records loaded, 1,200 records preserved. Zero unexplained data loss.
- **Mandatory PPT Rule 1:** Zero duplicate `OrderID` identifiers verified.
- **Mandatory PPT Rule 2:** Zero incorrectly formatted dates (100% ISO `YYYY-MM-DD`).
- **Strategic Imputation:** Preserved commercial uncertainty for missing `CouponCode` values without biasing statistical distributions.
- **Financial Consistency:** $\text{Quantity} \times \text{UnitPrice} \equiv \text{TotalPrice}$ verified across 100% of transactions.
- **Automated Testing:** 28 passing regression tests in `pytest`.
- **Audit Documentation:** Multi-format reporting in CSV, Markdown, and publication-ready PDF.

---

## 2. Core Objectives

1. **Strategic Imputation (Phase A):** Calculate missing-value percentages, profile missingness patterns, and apply defensible imputation without dropping records or assuming promotional intent.
2. **Integrity Audit (Phase B):** Audit exact row duplicates, primary key collisions, and distinguish legitimate repeat customers from unintended duplication.
3. **Data Standardization (Phase C):** Enforce strict ISO `YYYY-MM-DD` dates, eliminate whitespace, apply Title/UPPERCASE casing, and round monetary currencies to 2 decimal places.
4. **Data Quality Verification (Phase D):** Implement automated assertions ensuring zero duplicate IDs, zero invalid dates, and complete mathematical accuracy.
5. **Documentation & Deliverables (Phase E):** Produce clean CSV/Excel datasets, an exploratory analysis notebook, changelogs, and professional PDF reports.

---

## 3. Dataset Description

- **Source File:** `data/raw/Dataset for Data Analytics.xlsx` (Sheet: `Sheet1`)
- **Dimensions:** 1,200 rows $\times$ 14 columns
- **Date Span:** January 1, 2023 – June 30, 2025 (912 calendar days)
- **Primary Identifier:** `OrderID` (`ORD200000` to `ORD201199`)

### Column Schema

| # | Column Name | Raw Type | Cleaned Type | Business Meaning & Description |
|---|---|---|---|---|
| 1 | `OrderID` | `object` | `string` | Unique alphanumeric primary key (`ORD######`) |
| 2 | `Date` | `datetime64[us]` | `string (ISO)` | Transaction date standardized to `YYYY-MM-DD` |
| 3 | `CustomerID` | `object` | `string` | Unique customer identifier (`C#####`) |
| 4 | `Product` | `object` | `string` | Product purchased (7 categories, Title Case) |
| 5 | `Quantity` | `int64` | `int64` | Ordered unit count ($1 \le Q \le 5$) |
| 6 | `UnitPrice` | `float64` | `float64` | Price per unit in USD (rounded to 2 decimals) |
| 7 | `ShippingAddress` | `object` | `string` | Standardized delivery street address |
| 8 | `PaymentMethod` | `object` | `string` | Payment method (5 channels, Title Case) |
| 9 | `OrderStatus` | `object` | `string` | Fulfillment state (5 states, Title Case) |
| 10 | `TrackingNumber` | `object` | `string` | Unique shipment fulfillment key (`TRK########`) |
| 11 | `ItemsInCart` | `int64` | `int64` | Total items in cart ($1 \le I \le 10$, $\ge \text{Quantity}$) |
| 12 | `CouponCode` | `object` | `string` | Promo code applied (`FREESHIP`, `WINTER15`, `SAVE10`, or `NOT PROVIDED / NO COUPON`) |
| 13 | `ReferralSource` | `object` | `string` | Marketing acquisition channel (5 sources, Title Case) |
| 14 | `TotalPrice` | `float64` | `float64` | Line-item total in USD ($\text{Quantity} \times \text{UnitPrice}$) |

---

## 4. Technologies Used

- **Language:** Python `3.14.3`
- **Data Manipulation:** `pandas` (3.1.1), `numpy` (2.5.5)
- **Spreadsheet Engine:** `openpyxl` (3.1.5)
- **Data Visualization:** `matplotlib` (3.11.2), `seaborn` (0.13.2)
- **Automated Testing:** `pytest` (9.2.0)
- **PDF Report Generation:** `reportlab` (5.1.1)
- **Interactive Notebook:** `jupyter`, `ipykernel`

---

## 5. Project Architecture

```
DecodeLabs_Data_Analytics_Project_1/
├── data/
│   ├── raw/
│   │   └── Dataset for Data Analytics.xlsx     # Preserved original dataset (read-only)
│   └── cleaned/
│       ├── cleaned_dataset.csv                 # Cleaned submission dataset (CSV)
│       ├── cleaned_dataset.xlsx                # Cleaned submission dataset (Excel)
│       ├── cleaned_ecommerce_data.csv          # Pipeline compatibility alias
│       └── cleaned_ecommerce_data.xlsx         # Pipeline compatibility alias
├── notebooks/
│   └── 01_data_exploration.ipynb               # Comprehensive EDA & audit notebook
├── outputs/
│   ├── 01_missing_values.png                   # Missing value distribution chart
│   ├── 02_numerical_distributions.png          # Quantity, UnitPrice, TotalPrice histograms
│   ├── 03_categorical_distributions.png        # Frequency bar plots for categorical fields
│   ├── 04_totalprice_validation.png            # Qty*UnitPrice vs TotalPrice scatter plot
│   └── 05_outliers_boxplots.png                # Numerical outlier boundary boxplots
├── reports/
│   ├── data_quality_report.pdf                 # Executive Data Quality Report (PDF)
│   ├── data_cleaning_changelog.pdf             # Engineering Audit Trail (PDF)
│   ├── final_verification_report.pdf           # Automated Quality Certification (PDF)
│   ├── initial_data_quality_report.csv         # Column-level baseline audit metrics
│   ├── initial_data_quality_summary.txt        # Formal textual audit baseline
│   ├── duplicate_audit_report.csv              # Primary, fulfillment & composite key checks
│   ├── missing_values_analysis.csv             # Pre-cleaning missing value profiling
│   ├── missing_values_comparison.csv           # Before-and-after missing value comparison
│   ├── date_standardization_report.csv         # Date formatting validation metrics
│   ├── numerical_validation_report.csv         # Pricing & boundary precision verification
│   ├── text_standardization_report.csv         # Whitespace and casing audit summary
│   ├── data_cleaning_changelog.csv             # Structured cleaning change log
│   └── final_verification_report.csv           # 13 automated quality check results
├── src/
│   ├── __init__.py                             # Source package exposure
│   ├── data_loader.py                          # Safe loading & schema validation
│   ├── data_audit.py                           # Duplicate & integrity audit engine
│   ├── data_cleaning.py                        # Reusable cleaning & imputation pipeline
│   ├── data_validation.py                      # Automated validation & verification reporter
│   └── generate_reports.py                     # ReportLab PDF generation engine
├── tests/
│   ├── test_data_cleaning.py                   # Imputation & row-count preservation tests
│   ├── test_data_integrity.py                  # Primary key & relational integrity tests
│   ├── test_data_standardization.py            # ISO dates & text normalization tests
│   └── test_data_quality.py                    # Mandatory PPT & regression tests
├── .gitignore                                  # Git exclusion configuration
├── main.py                                     # Master end-to-end pipeline runner
└── requirements.txt                            # Verified dependency list
```

---

## 6. Data Cleaning & Engineering Methodology

### Phase A – Strategic Imputation
- **Finding:** Missing values were strictly confined to `CouponCode` (309 rows, 25.75%).
- **Business Rationale:** $\text{Quantity} \times \text{UnitPrice} = \text{TotalPrice}$ holds identically regardless of coupon presence. The 309 missing values represent transactions completed without entering a promo code, or instances where checkout UI logs omitted optional promo metadata.
- **Handling Strategy:** Mode imputation (`FREESHIP`) was rejected to prevent manufacturing promotions. Dropping rows was rejected to prevent discarding over $\$320,000$ in sales volume. Imputed with explicit categorical label `'NOT PROVIDED / NO COUPON'`.

### Phase B – Duplicate Audit & Non-Fabrication
- **Finding:** 0 exact duplicate rows, 0 duplicate `OrderID`s, 0 duplicate `TrackingNumber`s, and 0 composite key collisions.
- **Repeat Customers:** 11 customers placed 2 repeat purchases on distinct dates for distinct products. Confirmed as legitimate commercial retention.
- **Non-Fabrication Policy:** All 1,200 records preserved without artificial row dropping.

### Phase C – Data Standardization
- **Dates:** Validated and formatted to strict ISO `YYYY-MM-DD` strings.
- **Text:** Stripped leading/trailing whitespace, normalized multiple spaces, enforced UPPERCASE on IDs and Title Case on categories.
- **Numerics:** Enforced integer types for `Quantity` and `ItemsInCart`. Rounded `UnitPrice` and `TotalPrice` to 2 decimal places.

---

## 7. Execution Instructions

### 1. Environment Setup (PowerShell / Windows)

```powershell
# Activate local virtual environment
.\.venv\Scripts\Activate.ps1

# Verify Python version (Requires Python 3.10+)
python --version

# Verify required dependencies
python -c "import pandas, numpy, openpyxl, matplotlib, seaborn, reportlab, pytest; print('Environment verified!')"
```

### 2. Run Master Pipeline

Execute the end-to-end pipeline to load, clean, validate, and generate all outputs:

```powershell
python main.py
```

### 3. Run Automated Tests

Execute all 28 automated test assertions using `pytest`:

```powershell
pytest -v
```

---

## 8. Verified Results: Before vs After

| Metric | Raw Dataset (Before) | Cleaned Dataset (After) | Status |
| :--- | :---: | :---: | :---: |
| **Total Records** | 1,200 | 1,200 | **100% Preserved** |
| **Total Columns** | 14 | 14 | **Schema Intact** |
| **Missing Cells (CouponCode)** | 309 (25.75%) | 0 (0.00%) | **100% Imputed** |
| **Duplicate OrderIDs** | 0 | 0 | **100% Unique** |
| **Duplicate Complete Rows** | 0 | 0 | **Zero Duplication** |
| **Date Formatting Errors** | 0 | 0 (100% `YYYY-MM-DD`) | **Zero Errors** |
| **Price Calculation Discrepancies** | 0 | 0 ($0.00 difference) | **100% Consistent** |
| **Automated Tests Passed** | - | **28 / 28 Passed (100%)** | **ALL PASSED** |

---

## 9. Limitations

1. **Synthetic Address Uniformity:** All shipping addresses share the `<number> Main St` suffix, indicating synthetic or benchmark data generation.
2. **Promotional Value Tracking:** The dataset records coupon codes but applies no numerical line-item discount to `TotalPrice` (coupons functioned as shipping waivers or marketing tracking vouchers).
3. **Cart Granularity:** The dataset stores aggregate `ItemsInCart` count rather than individual cart basket composition.

---

## 10. Conclusion

The DecodeLabs Data Analytics Project 1 pipeline successfully demonstrates industrial data engineering rigor. By applying strategic categorical imputation, non-fabrication duplicate auditing, strict ISO temporal standardization, and 28 automated pytest validations, the dataset is certified complete, mathematically verified, and submission-ready.
