"""Phase 3: Data Preparation and Cleaning for DecodeLabs Project 2.

Operates on a working copy of the original Excel dataset without altering it.
Applies the documented cleaning strategy:
1. Preserves meaningful missingness in CouponCode by labeling NaN as 'No Coupon'.
2. Formats Date as YYYY-MM-DD for consistent CSV export.
3. Preserves all 1,200 rows, identifiers, and numeric values without silent deletions.

Writes:
- data/processed/cleaned_dataset.csv
- outputs/analysis_results/cleaning_log.csv
- reports/cleaning_report.md
"""

from pathlib import Path
import pandas as pd


RAW_DATASET_PATH = Path("Dataset for Data Analytics.xlsx")
CLEANED_DATASET_PATH = Path("data/processed/cleaned_dataset.csv")
CLEANING_LOG_PATH = Path("outputs/analysis_results/cleaning_log.csv")
CLEANING_REPORT_PATH = Path("reports/cleaning_report.md")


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


def clean_dataset(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Create a cleaned working copy of raw_df and return (cleaned_df, log_df)."""
    df = raw_df.copy(deep=True)
    log_entries = []

    # 1. CouponCode missingness
    missing_coupons = int(df["CouponCode"].isna().sum())
    df["CouponCode"] = df["CouponCode"].fillna("No Coupon")
    log_entries.append(
        {
            "step_id": 1,
            "column_name": "CouponCode",
            "operation": "Fill NaN with 'No Coupon'",
            "rows_affected": missing_coupons,
            "reason": "Preserve meaningful missingness (25.75% of orders) as an explicit category.",
            "rows_before": len(raw_df),
            "rows_after": len(df),
        }
    )

    # 2. Date formatting
    df["Date"] = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")
    log_entries.append(
        {
            "step_id": 2,
            "column_name": "Date",
            "operation": "Format datetime as YYYY-MM-DD string for CSV export",
            "rows_affected": len(df),
            "reason": "Ensure consistent ISO-8601 date representation across downstream tools.",
            "rows_before": len(raw_df),
            "rows_after": len(df),
        }
    )

    # 3. Documented non-removals
    log_entries.append(
        {
            "step_id": 3,
            "column_name": "ALL",
            "operation": "Retain all rows, identifiers, and statistical outliers unchanged",
            "rows_affected": 0,
            "reason": "Phase 2 found 0 exact duplicates, 0 whitespace/case errors, and 8 valid high-value TotalPrice orders.",
            "rows_before": len(raw_df),
            "rows_after": len(df),
        }
    )

    return df, pd.DataFrame(log_entries)


def build_cleaning_report(
    raw_df: pd.DataFrame, cleaned_df: pd.DataFrame, log_df: pd.DataFrame
) -> str:
    """Build Markdown report for reports/cleaning_report.md."""
    remaining_missing = int(cleaned_df.isna().sum().sum())
    remaining_dupes = int(cleaned_df.duplicated().sum())

    lines = [
        "# Data Preparation and Cleaning Report — Phase 3",
        "",
        "## 1. Source & Output Summary",
        f"- **Original Dataset (untouched):** `{RAW_DATASET_PATH.name}` (`{raw_df.shape[0]}` rows × `{raw_df.shape[1]}` columns)",
        f"- **Cleaned Working Dataset:** `{CLEANED_DATASET_PATH.as_posix()}` (`{cleaned_df.shape[0]}` rows × `{cleaned_df.shape[1]}` columns)",
        f"- **Remaining Missing Values:** `{remaining_missing}`",
        f"- **Remaining Exact Duplicate Rows:** `{remaining_dupes}`",
        "",
        "## 2. Cleaning Audit Trail",
        "",
        format_markdown_table(log_df),
        "",
        "## 3. Validation Checks",
        f"- Row count preserved: `{len(raw_df)}` -> `{len(cleaned_df)}`",
        f"- Column count preserved: `{raw_df.shape[1]}` -> `{cleaned_df.shape[1]}`",
        f"- `CouponCode` unique values after cleaning: `{sorted(cleaned_df['CouponCode'].unique().tolist())}`",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    """Execute Phase 3 cleaning and validate outputs."""
    if not RAW_DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {RAW_DATASET_PATH.resolve()}")

    raw_df = pd.read_excel(RAW_DATASET_PATH, sheet_name="Sheet1")
    cleaned_df, log_df = clean_dataset(raw_df)

    for path in [CLEANED_DATASET_PATH, CLEANING_LOG_PATH, CLEANING_REPORT_PATH]:
        path.parent.mkdir(parents=True, exist_ok=True)

    cleaned_df.to_csv(CLEANED_DATASET_PATH, index=False)
    log_df.to_csv(CLEANING_LOG_PATH, index=False)
    report_text = build_cleaning_report(raw_df, cleaned_df, log_df)
    CLEANING_REPORT_PATH.write_text(report_text, encoding="utf-8")

    # Reload and validate
    reloaded = pd.read_csv(CLEANED_DATASET_PATH)
    assert reloaded.shape == raw_df.shape
    assert int(reloaded.isna().sum().sum()) == 0
    assert int(reloaded.duplicated().sum()) == 0

    print(f"Cleaned dataset saved: {CLEANED_DATASET_PATH} ({reloaded.shape[0]} rows x {reloaded.shape[1]} cols)")
    print(f"Remaining missing values: {int(reloaded.isna().sum().sum())}")
    print(f"Remaining exact duplicates: {int(reloaded.duplicated().sum())}")


if __name__ == "__main__":
    main()
