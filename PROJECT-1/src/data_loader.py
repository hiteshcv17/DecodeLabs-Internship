"""
DecodeLabs Data Analytics Project 1
Module: data_loader.py
Description: Safe, reproducible loading of raw e-commerce data with schema verification.
"""

from pathlib import Path
import logging
from typing import Optional, Union
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

EXPECTED_COLUMNS = [
    "OrderID", "Date", "CustomerID", "Product", "Quantity", "UnitPrice",
    "ShippingAddress", "PaymentMethod", "OrderStatus", "TrackingNumber",
    "ItemsInCart", "CouponCode", "ReferralSource", "TotalPrice"
]

def load_raw_data(filepath: Optional[Union[str, Path]] = None) -> pd.DataFrame:
    """
    Safely loads raw Excel dataset from disk, verifies schema, and returns an isolated copy.
    Guarantees raw data immutability.
    """
    if filepath is None:
        # Default project raw data path
        base_dir = Path(__file__).resolve().parent.parent
        filepath = base_dir / "data" / "raw" / "Dataset for Data Analytics.xlsx"
    else:
        filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"Raw dataset file not found at: {filepath}")

    logger.info(f"Loading raw dataset from {filepath}...")
    df = pd.read_excel(filepath)

    # Validate column integrity
    missing_cols = set(EXPECTED_COLUMNS) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Schema mismatch! Missing expected columns: {missing_cols}")

    logger.info(f"Successfully loaded {len(df)} records and {len(df.columns)} columns.")
    return df.copy()
