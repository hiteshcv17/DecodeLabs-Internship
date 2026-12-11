"""Phase 4: Descriptive Statistical Analysis for DecodeLabs Project 2.

Computes descriptive statistics on the cleaned working dataset:
- Numerical columns: count, non-null count, mean, median, mode, std, variance,
  min, max, range, 25th/50th/75th percentiles, and IQR.
- Categorical columns: count, unique values, frequency & percentage distribution,
  and most frequent category.
- Date column: earliest date, latest date, coverage span, and monthly frequency.

Writes:
- outputs/analysis_results/numerical_summary.csv
- outputs/analysis_results/categorical_summary.csv
- outputs/analysis_results/date_summary.csv
- reports/descriptive_statistics_report.md
"""

from pathlib import Path
import pandas as pd


CLEANED_DATASET_PATH = Path("data/processed/cleaned_dataset.csv")
NUM_SUMMARY_PATH = Path("outputs/analysis_results/numerical_summary.csv")
CAT_SUMMARY_PATH = Path("outputs/analysis_results/categorical_summary.csv")
DATE_SUMMARY_PATH = Path("outputs/analysis_results/date_summary.csv")
REPORT_PATH = Path("reports/descriptive_statistics_report.md")

NUMERIC_COLS = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]
CATEGORICAL_COLS = ["Product", "PaymentMethod", "OrderStatus", "CouponCode", "ReferralSource"]


def format_markdown_table(df: pd.DataFrame) -> str:
    """Format a DataFrame as a GitHub-flavored Markdown table."""
    headers = [str(col) for col in df.columns]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for _, row in df.iterrows():
        values = [str(val).replace("|", "\\|") for val in row.tolist()]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def compute_numerical_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Compute descriptive statistics for numerical columns without pre-rounding."""
    total_rows = len(df)
    records = []
    for col in NUMERIC_COLS:
        s = df[col].dropna().astype(float)
        q25 = s.quantile(0.25)
        q50 = s.quantile(0.50)
        q75 = s.quantile(0.75)
        min_val = s.min()
        max_val = s.max()
        modes = s.mode()
        if col in ("Quantity", "ItemsInCart"):
            mode_str = ", ".join(str(int(m)) for m in modes.tolist())
        else:
            max_freq = int(s.value_counts().iloc[0])
            mode_str = (
                f"{modes.iloc[0]:.2f} (freq={max_freq})"
                if len(modes) == 1
                else f"Multiple ({len(modes)} values, freq={max_freq})"
            )

        records.append(
            {
                "column_name": col,
                "total_rows": total_rows,
                "non_null_count": int(s.count()),
                "mean": round(float(s.mean()), 4),
                "median": round(float(s.median()), 4),
                "mode": mode_str,
                "std_dev": round(float(s.std(ddof=1)), 4),
                "variance": round(float(s.var(ddof=1)), 4),
                "min": round(float(min_val), 4),
                "max": round(float(max_val), 4),
                "range": round(float(max_val - min_val), 4),
                "p25": round(float(q25), 4),
                "p50": round(float(q50), 4),
                "p75": round(float(q75), 4),
                "iqr": round(float(q75 - q25), 4),
            }
        )
    return pd.DataFrame(records)


def compute_categorical_summary(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute frequency and percentage distributions for categorical columns."""
    total_rows = len(df)
    detail_records = []
    overview_records = []

    for col in CATEGORICAL_COLS:
        s = df[col]
        non_null_count = int(s.notna().sum())
        unique_count = int(s.nunique(dropna=True))
        counts = s.value_counts(dropna=False)
        top_category = str(counts.index[0])
        top_count = int(counts.iloc[0])
        top_pct = round((top_count / total_rows) * 100.0, 2)

        overview_records.append(
            {
                "column_name": col,
                "total_rows": total_rows,
                "non_null_count": non_null_count,
                "unique_values": unique_count,
                "most_frequent_category": top_category,
                "top_count": top_count,
                "top_percentage": top_pct,
            }
        )

        for cat, cnt in counts.items():
            detail_records.append(
                {
                    "column_name": col,
                    "category": str(cat),
                    "count": int(cnt),
                    "percentage": round((int(cnt) / total_rows) * 100.0, 2),
                    "non_null_count": non_null_count,
                    "unique_values": unique_count,
                }
            )

    return pd.DataFrame(detail_records), pd.DataFrame(overview_records)


def compute_date_summary(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Compute date coverage and monthly record frequency."""
    dates = pd.to_datetime(df["Date"])
    earliest = dates.min()
    latest = dates.max()
    coverage_days = int((latest - earliest).days)
    distinct_dates = int(dates.nunique())

    monthly = (
        dates.dt.to_period("M")
        .value_counts()
        .sort_index()
        .rename_axis("year_month")
        .reset_index(name="order_count")
    )
    monthly["year_month"] = monthly["year_month"].astype(str)
    monthly["percentage"] = (monthly["order_count"] / len(df) * 100.0).round(2)

    meta = {
        "earliest_date": str(earliest.date()),
        "latest_date": str(latest.date()),
        "coverage_days": coverage_days,
        "distinct_dates": distinct_dates,
        "total_months": len(monthly),
        "min_monthly_orders": int(monthly["order_count"].min()),
        "max_monthly_orders": int(monthly["order_count"].max()),
        "mean_monthly_orders": round(float(monthly["order_count"].mean()), 2),
    }
    return monthly, meta


def build_report(
    df: pd.DataFrame,
    num_df: pd.DataFrame,
    cat_detail_df: pd.DataFrame,
    cat_overview_df: pd.DataFrame,
    date_df: pd.DataFrame,
    date_meta: dict,
) -> str:
    """Build Markdown report for reports/descriptive_statistics_report.md."""
    lines = [
        "# Descriptive Statistical Analysis Report — Phase 4",
        "",
        f"- **Dataset Analyzed:** `{CLEANED_DATASET_PATH.as_posix()}` (`{df.shape[0]}` rows × `{df.shape[1]}` columns)",
        "- **Scope Note:** Identifier columns (`OrderID`, `CustomerID`, `TrackingNumber`) and high-cardinality text (`ShippingAddress`, `655` unique values) are excluded from numerical/categorical distribution tables.",
        "",
        "## 1. Numerical Columns Summary",
        "",
        format_markdown_table(num_df),
        "",
        "### Factual Interpretations (Numerical)",
        "- `Quantity` ranges from `1` to `5` (mean `2.95`, median `3`, IQR `2`), with `1` as the most frequent quantity.",
        "- `UnitPrice` spans `11.39` to `699.93` (mean `356.41`, median `364.21`, std dev `197.18`).",
        "- `ItemsInCart` ranges from `1` to `10` (mean `5.485`, median `5`, IQR `3`), with `5` as the most frequent count.",
        "- `TotalPrice` ranges from `11.39` to `3456.40` (mean `1053.97`, median `823.62`, std dev `819.86`, IQR `1167.96`). The mean exceeds the median, indicating right-skewness.",
        "",
        "## 2. Categorical Columns Overview",
        "",
        format_markdown_table(cat_overview_df),
        "",
        "### Detailed Frequency & Percentage Distributions",
        "",
        format_markdown_table(cat_detail_df),
        "",
        "### Factual Interpretations (Categorical)",
        "- All 5 categorical columns show relatively balanced distributions across their categories.",
        "- `Product` counts range between `156` (`Phone`, `13.00%`) and `181` (`Printer`, `15.08%`).",
        "- `OrderStatus` is distributed across `Cancelled` (`250`, `20.83%`), `Returned` (`247`, `20.58%`), `Pending` (`237`, `19.75%`), `Shipped` (`235`, `19.58%`), and `Delivered` (`231`, `19.25%`).",
        "- `CouponCode` has `FREESHIP` (`313`, `26.08%`), `No Coupon` (`309`, `25.75%`), `WINTER15` (`292`, `24.33%`), and `SAVE10` (`286`, `23.83%`).",
        "",
        "## 3. Date Coverage & Monthly Frequency (`Date`)",
        f"- **Earliest Date:** `{date_meta['earliest_date']}`",
        f"- **Latest Date:** `{date_meta['latest_date']}`",
        f"- **Date Coverage:** `{date_meta['coverage_days']}` days (`{date_meta['distinct_dates']}` distinct order dates across `{date_meta['total_months']}` months)",
        f"- **Monthly Order Volume:** Min `{date_meta['min_monthly_orders']}`, Max `{date_meta['max_monthly_orders']}`, Mean `{date_meta['mean_monthly_orders']}` orders/month.",
        "",
        format_markdown_table(date_df),
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    """Execute Phase 4 descriptive statistical analysis."""
    if not CLEANED_DATASET_PATH.exists():
        raise FileNotFoundError(f"Cleaned dataset not found at {CLEANED_DATASET_PATH.resolve()}")

    df = pd.read_csv(CLEANED_DATASET_PATH)

    num_df = compute_numerical_summary(df)
    cat_detail_df, cat_overview_df = compute_categorical_summary(df)
    date_df, date_meta = compute_date_summary(df)

    for path in [NUM_SUMMARY_PATH, CAT_SUMMARY_PATH, DATE_SUMMARY_PATH, REPORT_PATH]:
        path.parent.mkdir(parents=True, exist_ok=True)

    num_df.to_csv(NUM_SUMMARY_PATH, index=False)
    cat_detail_df.to_csv(CAT_SUMMARY_PATH, index=False)
    date_df.to_csv(DATE_SUMMARY_PATH, index=False)

    report_text = build_report(df, num_df, cat_detail_df, cat_overview_df, date_df, date_meta)
    REPORT_PATH.write_text(report_text, encoding="utf-8")

    # Verification assertions
    assert len(num_df) == len(NUMERIC_COLS)
    assert int(date_df["order_count"].sum()) == len(df)

    print("Numerical Summary:")
    print(num_df.to_string(index=False))
    print("\nCategorical Overview:")
    print(cat_overview_df.to_string(index=False))
    print("\nDate Metadata:", date_meta)


if __name__ == "__main__":
    main()
