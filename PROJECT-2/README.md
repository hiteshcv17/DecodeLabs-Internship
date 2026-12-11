# DecodeLabs – Data Analytics Project 2: Exploratory Data Analysis (EDA)

## Project Objective
Perform a rigorous, reproducible Exploratory Data Analysis (EDA) on the supplied e-commerce order dataset, progressing through dataset discovery, data quality auditing, documented cleaning, descriptive statistics, univariate/bivariate pattern analysis, publication-quality visualization, and analytical storytelling.

## Dataset Source & Filename
- **Original Dataset (Unmodified):** `Dataset for Data Analytics.xlsx` (`Sheet1`, `1,200` rows × `14` columns, spanning `2023-01-01` to `2025-06-30`)
- **Cleaned Working Dataset:** `data/processed/cleaned_dataset.csv` (`1,200` rows × `14` columns, `0` missing values, `0` exact duplicates)

## Tools & Libraries
- **Python:** `3.14.3`
- **Libraries:** `pandas` (`3.0.2`), `openpyxl` (`3.1.5`), `matplotlib` (`3.11.2`), `pillow` (`12.2.0`)

## Project Structure
```text
DecodeLabs_Data_Analytics_Project_2/
├── Dataset for Data Analytics.xlsx          # Original raw dataset (untouched)
├── README.md                                # Project overview and usage instructions
├── requirements.txt                         # Pinned Python dependencies
├── data/
│   └── processed/
│       └── cleaned_dataset.csv              # Cleaned working copy
├── outputs/
│   ├── analysis_results/                    # CSV summaries & audit logs
│   │   ├── data_dictionary.csv
│   │   ├── missing_values.csv
│   │   ├── duplicate_audit.csv
│   │   ├── data_quality_audit.csv
│   │   ├── cleaning_log.csv
│   │   ├── numerical_summary.csv
│   │   ├── categorical_summary.csv
│   │   ├── date_summary.csv
│   │   ├── correlation_matrix.csv
│   │   └── outlier_analysis.csv
│   └── charts/                              # High-resolution (300 DPI) PNG charts
│       ├── eda_01_totalprice_distribution.png
│       ├── eda_02_categorical_breakdown.png
│       ├── eda_03_correlation_heatmap.png
│       ├── eda_04_unitprice_vs_totalprice_by_quantity.png
│       ├── eda_05_totalprice_by_product_boxplot.png
│       └── eda_06_monthly_trends.png
├── reports/                                 # Phase & final Markdown reports
│   ├── dataset_overview.md
│   ├── data_quality_report.md
│   ├── cleaning_report.md
│   ├── descriptive_statistics_report.md
│   ├── pattern_analysis.md
│   ├── visualization_report.md
│   ├── key_findings.md
│   ├── insights_and_recommendations.md
│   └── final_eda_report.md
└── src/                                     # Modular Python scripts per phase
    ├── phase1_discovery.py
    ├── phase2_quality_audit.py
    ├── phase3_cleaning.py
    ├── phase4_descriptive_stats.py
    ├── phase5_exploratory_analysis.py
    └── phase6_visualizations.py
```

## How to Install Dependencies
```bash
pip install -r requirements.txt
```

## How to Run the Analysis
Run the scripts in order from the project root directory:
```bash
python src/phase1_discovery.py
python src/phase2_quality_audit.py
python src/phase3_cleaning.py
python src/phase4_descriptive_stats.py
python src/phase5_exploratory_analysis.py
python src/phase6_visualizations.py
```

## Main Findings
- **Clean Structural Integrity:** `0` exact duplicates, `0` duplicate `OrderID`/`TrackingNumber` values, `0` negative/zero numerical values, and `0` invalid dates. Only `CouponCode` had missing values (`309` rows, `25.75%`), preserved as `"No Coupon"`.
- **Right-Skewed Order Values:** `TotalPrice` averages `1,053.97` vs. median `823.62` (`IQR = 1,167.96`, max `3,456.40`), driven by `UnitPrice` (`r = 0.7171`) and `Quantity` (`r = 0.6153`).
- **High Cancellation & Return Share:** `497` of `1,200` orders (`41.42%`) are `Cancelled` (`250`) or `Returned` (`247`).
- **Domain Caveats:** `TotalPrice` equals `Quantity * UnitPrice` even when `SAVE10`/`WINTER15` coupons are present; all `ShippingAddress` entries end with `"Main St"`; and category/product-price distributions are unusually uniform, indicating synthetic or anonymized sample data.

## Output Locations
- **Cleaned Data:** `data/processed/cleaned_dataset.csv`
- **Tabular Summaries:** `outputs/analysis_results/`
- **Visualizations:** `outputs/charts/`
- **Final Report:** `reports/final_eda_report.md`
