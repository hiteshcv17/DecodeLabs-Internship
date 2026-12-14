"""Phase 1: Reproducible data understanding and preparation script.

Reads the original Excel workbook without modifying it, validates schema and
mathematical consistency, excludes sensitive columns, adds non-destructive
calendar/helper columns, and writes a clean analytical CSV for visualization.
"""

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "Dataset for Data Analytics.xlsx"
PREPARED_DATA_PATH = PROJECT_ROOT / "data" / "orders_prepared.csv"

SENSITIVE_COLUMNS = ["CustomerID", "ShippingAddress", "TrackingNumber"]


def load_and_validate(path: Path) -> pd.DataFrame:
    """Load the raw Excel dataset and run non-destructive integrity checks."""
    if not path.exists():
        raise FileNotFoundError(f"Source dataset not found: {path}")

    df = pd.read_excel(path, sheet_name="Sheet1")
    df["Date"] = pd.to_datetime(df["Date"], errors="raise")

    for col in ["Quantity", "ItemsInCart"]:
        df[col] = pd.to_numeric(df[col], errors="raise").astype("int64")
    for col in ["UnitPrice", "TotalPrice"]:
        df[col] = pd.to_numeric(df[col], errors="raise").astype("float64")

    dup_rows = int(df.duplicated().sum())
    dup_orders = int(df["OrderID"].duplicated().sum())
    if dup_rows > 0 or dup_orders > 0:
        raise ValueError(
            f"Unexpected duplicates found: rows={dup_rows}, OrderID={dup_orders}"
        )

    price_diff = (df["TotalPrice"] - df["Quantity"] * df["UnitPrice"]).abs().max()
    if price_diff > 1e-6:
        raise ValueError(
            f"TotalPrice != Quantity * UnitPrice (max diff={price_diff:.6f})"
        )

    return df


def prepare_analytical_dataset(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Exclude sensitive columns and add non-destructive helper columns."""
    df = raw_df.drop(columns=SENSITIVE_COLUMNS).copy()

    df["OrderYear"] = df["Date"].dt.year
    df["OrderMonth"] = df["Date"].dt.month
    df["OrderYearMonth"] = df["Date"].dt.to_period("M").astype(str)
    df["OrderQuarter"] = df["Date"].dt.to_period("Q").astype(str)
    df["HasCoupon"] = df["CouponCode"].notna()
    df["AdditionalCartItems"] = df["ItemsInCart"] - df["Quantity"]

    return df


def main() -> None:
    """Run Phase 1 preparation and print validation metrics."""
    raw_df = load_and_validate(RAW_DATA_PATH)
    prepared_df = prepare_analytical_dataset(raw_df)

    PREPARED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    prepared_df.to_csv(PREPARED_DATA_PATH, index=False)

    reloaded_df = pd.read_csv(PREPARED_DATA_PATH, parse_dates=["Date"])

    print(f"Original shape: {raw_df.shape}")
    print(f"Prepared shape: {reloaded_df.shape}")
    print(f"Excluded sensitive columns: {SENSITIVE_COLUMNS}")
    print(
        "Added non-destructive columns: "
        "['OrderYear', 'OrderMonth', 'OrderYearMonth', 'OrderQuarter', "
        "'HasCoupon', 'AdditionalCartItems']"
    )
    print(f"Date range: {reloaded_df['Date'].min().date()} to {reloaded_df['Date'].max().date()}")
    print(f"Original TotalPrice sum: {raw_df['TotalPrice'].sum():,.2f}")
    print(f"Prepared TotalPrice sum: {reloaded_df['TotalPrice'].sum():,.2f}")
    print(f"CouponCode nulls preserved: {int(reloaded_df['CouponCode'].isna().sum())}")
    print(
        "Sensitive columns present in output: "
        f"{[c for c in SENSITIVE_COLUMNS if c in reloaded_df.columns]}"
    )


if __name__ == "__main__":
    main()
