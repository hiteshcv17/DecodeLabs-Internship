# Phase 6 – Final Quality Audit Report

**Overall Result:** **Pass with limitations**  
*(All technical, integrity, visualization, storytelling, and submission checks passed; the "with limitations" designation reflects inherent dataset scope constraints—such as gross pre-discount `TotalPrice`, partial-year 2025 coverage, and absence of cost/margin/refund rules—which are transparently documented across all deliverables.)*

---

## 1. Audit Checklist & Verification Results

### A. Data Integrity — **PASS**
- **Original Workbook Unchanged:** [Dataset for Data Analytics.xlsx](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/Dataset%20for%20Data%20Analytics.xlsx) remains intact (`107,744` bytes, `Sheet1`, `1,200 × 14`).
- **Dimensions & Missing Values:** Confirmed `1,200` rows in both raw (`14` cols) and prepared (`17` cols) datasets; `309` `CouponCode` nulls preserved without silent replacement.
- **Transformations Documented:** Additive calendar/helper columns (`OrderYear`, `OrderMonth`, `OrderYearMonth`, `OrderQuarter`, `HasCoupon`, `AdditionalCartItems`) are documented in [phase1_data_preparation.md](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/reports/phase1_data_preparation.md).
- **No Silent Row Removal:** `0` rows removed; `0` duplicate `OrderID`s.
- **Sensitive Fields Excluded:** `CustomerID`, `ShippingAddress`, and `TrackingNumber` are absent from [orders_prepared.csv](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/data/orders_prepared.csv), all 5 PNG charts, the PPTX, and the DOCX.

### B. Analytical Correctness — **PASS**
- **Recalculated Key Metrics:** Independently verified from raw workbook: `1,200` orders, `3,535` units (`Quantity`), `1,264,761.96` gross `TotalPrice`, overall AOV `1,053.97`, `Cancelled + Returned` = `497` orders (`41.42%`, `519,673.91`), and H1 progression `286,501.52` (`2023 H1`) → `257,059.34` (`2024 H1`) → `231,882.85` (`2025 H1`).
- **Metric & Causation Discipline:** `TotalPrice` is consistently defined as **recorded gross order value (`Quantity × UnitPrice`), not recognized revenue**. No causal claims are made from descriptive data.
- **Date & Category Grouping:** All `10` quarters (`2023Q1`–`2025Q2`) and all `Product`, `OrderStatus`, `ReferralSource`, and `PaymentMethod` aggregations match printed summary tables.

### C. Visualization Quality — **PASS**
- All 5 approved PNGs in `outputs/charts/` open cleanly (`PIL.Image.verify()` passed) and were visually inspected.
- Zero-based axes enforced on all bar charts and the quarterly line chart.
- Direct labels, restrained palette, colorblind-safe Okabe-Ito + hatch encoding on stacked bars, action titles, explicit denominators, and wrapped two-line footnotes verified with no clipping.

### D. Storytelling Quality — **PASS**
- [Project4_Executive_Presentation.pptx](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/outputs/Project4_Executive_Presentation.pptx) and [phase4_insights_and_scr_story.md](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/reports/phase4_insights_and_scr_story.md) follow the Situation–Complication–Resolution (SCR) structure, use action titles, state the "So What?" and next steps, and disclose limitations honestly.

### E. Technical Quality — **PASS**
- **Clean Reproducibility:** Executed [prepare_data.py](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/src/prepare_data.py), [generate_charts.py](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/src/generate_charts.py), and [build_deliverables.py](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/src/build_deliverables.py) sequentially in a fresh session—all exited with code `0`.
- **No Machine-Specific Paths:** Verified all `.py` scripts use `Path(__file__).resolve().parent.parent` relative paths.
- **Tested Dependencies:** Python `3.14` with `pandas` (`3.0.2`), `matplotlib` (`3.11.2`), `python-pptx` (`1.0.2`), `python-docx` (`1.2.0`), `Pillow` (`12.2.0`), and `openpyxl`.

### F. Submission Quality — **PASS**
- Re-opened and inspected `Project4_Executive_Presentation.pptx` (`10` slides, `5` embedded charts, `0` out-of-bounds shapes) and `Project4_Final_Report.docx` (`10` headings, `5` embedded charts).

---

## 2. Issues Found & Corrections Made
- **Minor Issue Found:** Automated PII regex scanning flagged a single illustrative street-address example (`928 Main St`) in the `ShippingAddress` description row of `reports/phase0_dataset_audit.md`.
- **Correction Made:** Replaced the example string with `(redacted)` in [phase0_dataset_audit.md](file:///c:/Users/hites/Documents/DecodeLabs_Data_Analytics_Project_4/reports/phase0_dataset_audit.md) and re-ran the PII scan across all `src/`, `reports/`, `outputs/Project4_Executive_Presentation.pptx`, and `outputs/Project4_Final_Report.docx` files (**PASS**).

---

## 3. Remaining Limitations (Inherent to Dataset)
1. `TotalPrice` is gross (`Quantity × UnitPrice`), pre-discount, and not recognized revenue.
2. No COGS, margin, shipping cost, CAC, or cancellation/return reason codes are present.
3. `2025` covers `Jan–Jun` (H1) only.
4. Only `11` of `1,189` customers placed `2` orders.

---

## 4. Exact Paths of Final Deliverables
- **Source Workbook (Unchanged):** `Dataset for Data Analytics.xlsx`
- **Prepared Dataset:** `data/orders_prepared.csv`
- **Scripts:** `src/prepare_data.py`, `src/generate_charts.py`, `src/build_deliverables.py`
- **Validated Charts:**
  - `outputs/charts/order_status_breakdown.png`
  - `outputs/charts/quarterly_order_trend.png`
  - `outputs/charts/product_performance_status_mix.png`
  - `outputs/charts/referral_source_performance.png`
  - `outputs/charts/payment_method_aov.png`
- **Executive Presentation (PPTX):** `outputs/Project4_Executive_Presentation.pptx`
- **Final Report (DOCX):** `outputs/Project4_Final_Report.docx`
- **Phase Reports:** `reports/phase0_dataset_audit.md`, `reports/phase1_data_preparation.md`, `reports/phase2_business_questions_and_chart_plan.md`, `reports/phase3_visualization_validation.md`, `reports/phase4_insights_and_scr_story.md`, `reports/final_quality_audit.md`
