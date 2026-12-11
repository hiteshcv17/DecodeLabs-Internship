"""Phase 1: Dataset Discovery and Understanding for DecodeLabs Project 2.

Reads the original Excel dataset without modifying it, inspects workbook
structure, schema, memory usage, categorical frequencies, and column-name
integrity, and writes:
- outputs/analysis_results/data_dictionary.csv
- reports/dataset_overview.md
"""

from pathlib import Path
import re
import openpyxl
import pandas as pd


DATASET_PATH = Path("Dataset for Data Analytics.xlsx")
DATA_DICT_PATH = Path("outputs/analysis_results/data_dictionary.csv")
OVERVIEW_REPORT_PATH = Path("reports/dataset_overview.md")

POSSIBLE_MEANINGS = {
    "OrderID": "Unique order identifier (format ORD######; 1,200 unique values).",
    "Date": "Order date (2023-01-01 to 2025-06-30).",
    "CustomerID": "Customer identifier (format C#####; 1,189 unique values).",
    "Product": "Purchased product category (7 distinct item types).",
    "Quantity": "Number of units ordered for the product (integer 1 to 5).",
    "UnitPrice": "Price per unit of the product (float; varies per order).",
    "ShippingAddress": "Street address for shipping (all values end with 'Main St').",
    "PaymentMethod": "Payment method used for the order (5 categories).",
    "OrderStatus": "Current status of the order (5 categories, e.g., Shipped, Cancelled).",
    "TrackingNumber": "Unique shipment tracking identifier (format TRK########).",
    "ItemsInCart": "Total items in shopping cart (integer 1 to 10; always >= Quantity).",
    "CouponCode": "Promotional coupon code applied (3 codes; 309 missing values).",
    "ReferralSource": "Marketing or referral channel (5 categories).",
    "TotalPrice": "Order total amount (equals Quantity * UnitPrice for all 1,200 rows).",
}

COLUMN_CLASSIFICATION = {
    "Identifier": ["OrderID", "CustomerID", "TrackingNumber"],
    "Date / Time": ["Date"],
    "Numerical": ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"],
    "Categorical": ["Product", "PaymentMethod", "OrderStatus", "CouponCode", "ReferralSource"],
    "Text / Free-form": ["ShippingAddress"],
}


def inspect_excel_sheets(filepath: Path) -> list[str]:
    """Return sheet names from an Excel workbook without loading all cell data."""
    workbook = openpyxl.load_workbook(filepath, read_only=True)
    try:
        return list(workbook.sheetnames)
    finally:
        workbook.close()


def check_column_name_issues(columns: pd.Index) -> list[str]:
    """Check for duplicate column names, leading/trailing spaces, or non-alphanumeric chars."""
    issues = []
    if columns.duplicated().any():
        dupes = columns[columns.duplicated()].tolist()
        issues.append(f"Duplicate column names found: {dupes}")

    for col in columns:
        col_str = str(col)
        if col_str != col_str.strip():
            issues.append(f"Column '{col_str}' has leading or trailing whitespace.")
        if not re.fullmatch(r"[A-Za-z0-9_]+", col_str):
            issues.append(f"Column '{col_str}' contains non-alphanumeric characters.")
    return issues


def build_data_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    """Create a data dictionary DataFrame from the loaded dataset."""
    records = []
    for col in df.columns:
        non_null = int(df[col].notna().sum())
        missing = int(df[col].isna().sum())
        unique_count = int(df[col].nunique(dropna=True))
        records.append(
            {
                "column_name": col,
                "data_type": str(df[col].dtype),
                "non_null_count": non_null,
                "missing_count": missing,
                "unique_count": unique_count,
                "possible_meaning": POSSIBLE_MEANINGS.get(
                    col, "Not determined without domain confirmation."
                ),
            }
        )
    return pd.DataFrame(records)


def format_markdown_table(df: pd.DataFrame) -> str:
    """Format a small DataFrame as a GitHub-flavored Markdown table."""
    headers = [str(col) for col in df.columns]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for _, row in df.iterrows():
        values = [str(val).replace("|", "\\|") for val in row.tolist()]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def build_overview_report(
    filepath: Path,
    sheets: list[str],
    df: pd.DataFrame,
    data_dict: pd.DataFrame,
    col_issues: list[str],
) -> str:
    """Generate the Markdown content for reports/dataset_overview.md."""
    rows, cols = df.shape
    memory_bytes = int(df.memory_usage(deep=True).sum())
    memory_kb = memory_bytes / 1024.0

    lines = [
        "# Dataset Overview — Phase 1: Discovery and Understanding",
        "",
        "## 1. File & Workbook Metadata",
        f"- **Filename:** `{filepath.name}`",
        f"- **Format:** Excel Workbook (`.xlsx`)",
        f"- **Sheets ({len(sheets)}):** {', '.join(f'`{s}`' for s in sheets)}",
        f"- **Loaded Sheet:** `{sheets[0]}`",
        f"- **Total Rows:** `{rows}`",
        f"- **Total Columns:** `{cols}`",
        f"- **Memory Usage (deep):** `{memory_bytes:,}` bytes (`{memory_kb:.2f}` KB)",
        "",
        "## 2. Column Name Integrity Check",
    ]
    if col_issues:
        lines.extend(f"- {issue}" for issue in col_issues)
    else:
        lines.append(
            "- No duplicate column names, leading/trailing whitespace, or special-character issues detected."
        )

    lines.extend(
        [
            "",
            "## 3. Column Classification (Based on Observed Values)",
        ]
    )
    for group, group_cols in COLUMN_CLASSIFICATION.items():
        lines.append(f"- **{group}:** {', '.join(f'`{c}`' for c in group_cols)}")

    lines.extend(
        [
            "",
            "## 4. Data Dictionary",
            "",
            format_markdown_table(data_dict),
            "",
            "## 5. Sample Records (First 5 Rows)",
            "",
            format_markdown_table(df.head(5)),
            "",
            "## 6. Categorical Value Frequencies",
            "",
        ]
    )

    categorical_cols = COLUMN_CLASSIFICATION["Categorical"]
    for col in categorical_cols:
        counts = df[col].value_counts(dropna=False)
        freq_df = pd.DataFrame(
            {
                "Value": ["(Missing / NaN)" if pd.isna(idx) else str(idx) for idx in counts.index],
                "Count": counts.values,
                "Percentage": [f"{(val / rows) * 100:.2f}%" for val in counts.values],
            }
        )
        lines.extend([f"### `{col}`", "", format_markdown_table(freq_df), ""])

    exact_total_matches = int(
        (df["TotalPrice"].round(2) == (df["Quantity"] * df["UnitPrice"]).round(2)).sum()
    )
    all_main_st = int(df["ShippingAddress"].str.endswith("Main St").sum())
    cancelled_with_trk = int(
        ((df["OrderStatus"] == "Cancelled") & df["TrackingNumber"].notna()).sum()
    )
    pending_with_trk = int(
        ((df["OrderStatus"] == "Pending") & df["TrackingNumber"].notna()).sum()
    )

    lines.extend(
        [
            "## 7. Potential Data-Quality Concerns & Ambiguities",
            f"- **Missing `CouponCode` values:** `309` rows (`{(309 / rows) * 100:.2f}%`) have `NaN` in `CouponCode`. Needs confirmation whether `NaN` means no coupon was applied.",
            f"- **Coupon codes vs. `TotalPrice`:** `TotalPrice` equals `round(Quantity * UnitPrice, 2)` in `{exact_total_matches}` of `{rows}` rows, meaning `SAVE10`, `WINTER15`, and `FREESHIP` are not subtracted from `TotalPrice` (or `UnitPrice` is already net).",
            f"- **Synthetic-looking `ShippingAddress`:** All `{all_main_st}` of `{rows}` records end with `Main St` (e.g., `928 Main St`).",
            f"- **Tracking numbers on non-shipped orders:** `{cancelled_with_trk}` `Cancelled` orders and `{pending_with_trk}` `Pending` orders still have a non-null unique `TrackingNumber`.",
            "- **Variable `UnitPrice` per `Product`:** There are `1,193` unique `UnitPrice` values across only `7` distinct `Product` categories (ranging from `11.39` to `699.93`).",
            "- **High cancellation/return rate:** `250` `Cancelled` + `247` `Returned` = `497` orders (`41.42%` of all rows), which may affect revenue calculations depending on business rules.",
        ]
    )

    return "\n".join(lines) + "\n"


def main() -> None:
    """Run Phase 1 dataset discovery and write deliverables."""
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {DATASET_PATH.resolve()}")

    sheets = inspect_excel_sheets(DATASET_PATH)
    if not sheets:
        raise ValueError("Excel workbook contains no sheets.")

    df = pd.read_excel(DATASET_PATH, sheet_name=sheets[0])

    col_issues = check_column_name_issues(df.columns)
    data_dict = build_data_dictionary(df)

    DATA_DICT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OVERVIEW_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    data_dict.to_csv(DATA_DICT_PATH, index=False)
    report_text = build_overview_report(DATASET_PATH, sheets, df, data_dict, col_issues)
    OVERVIEW_REPORT_PATH.write_text(report_text, encoding="utf-8")

    # Verification
    saved_dict = pd.read_csv(DATA_DICT_PATH)
    assert len(saved_dict) == df.shape[1], (
        f"Data dictionary row count ({len(saved_dict)}) != dataset column count ({df.shape[1]})"
    )
    assert f"**Total Rows:** `{df.shape[0]}`" in report_text
    assert f"**Total Columns:** `{df.shape[1]}`" in report_text

    print(f"Verified dataset shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"Wrote: {DATA_DICT_PATH}")
    print(f"Wrote: {OVERVIEW_REPORT_PATH}")


if __name__ == "__main__":
    main()
