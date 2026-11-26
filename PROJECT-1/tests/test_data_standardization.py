"""
DecodeLabs Data Analytics Project 1
Unit Tests: test_data_standardization.py
Verification of date formatting (YYYY-MM-DD), text casing, numerical precision, and business logic.
"""

import pytest
import pandas as pd
from pathlib import Path
from src.data_loader import load_raw_data
from src.data_cleaning import DataCleaner

@pytest.fixture
def raw_df():
    return load_raw_data()

@pytest.fixture
def cleaner():
    return DataCleaner()

@pytest.fixture
def cleaned_df(cleaner, raw_df):
    return cleaner.clean_dataset(raw_df)

def test_date_standardization_format(cleaned_df):
    """Verify that all dates adhere strictly to YYYY-MM-DD regex pattern."""
    assert cleaned_df["Date"].dtype == object or str(cleaned_df["Date"].dtype).startswith("str")
    date_pattern = r"^\d{4}-\d{2}-\d{2}$"
    assert cleaned_df["Date"].str.match(date_pattern).all()
    assert cleaned_df["Date"].isnull().sum() == 0

def test_text_standardization_whitespace_and_casing(cleaned_df):
    """Verify that text columns have no leading/trailing whitespace and adhere to casing conventions."""
    text_cols = ["OrderID", "CustomerID", "Product", "ShippingAddress", "PaymentMethod", "OrderStatus", "TrackingNumber", "CouponCode", "ReferralSource"]
    for col in text_cols:
        s = cleaned_df[col].astype(str)
        # No leading/trailing whitespace
        assert (s == s.str.strip()).all()
        # No double spaces
        assert (~s.str.contains(r"\s{2,}")).all()

    # Uppercase columns
    for col in ["OrderID", "CustomerID", "TrackingNumber"]:
        assert (cleaned_df[col] == cleaned_df[col].str.upper()).all()

    # Title case columns
    for col in ["Product", "PaymentMethod", "OrderStatus", "ReferralSource"]:
        assert (cleaned_df[col] == cleaned_df[col].str.title()).all()

def test_numerical_standardization_types_and_bounds(cleaned_df):
    """Verify exact integer and float types, non-negativity, and bounds."""
    assert cleaned_df["Quantity"].dtype in [int, "int64", "int32"]
    assert cleaned_df["ItemsInCart"].dtype in [int, "int64", "int32"]
    assert cleaned_df["UnitPrice"].dtype in [float, "float64"]
    assert cleaned_df["TotalPrice"].dtype in [float, "float64"]

    assert (cleaned_df["Quantity"] >= 1).all()
    assert (cleaned_df["Quantity"] <= 5).all()
    assert (cleaned_df["ItemsInCart"] >= cleaned_df["Quantity"]).all()
    assert (cleaned_df["UnitPrice"] > 0).all()
    assert (cleaned_df["TotalPrice"] > 0).all()

def test_business_calculation_consistency(cleaned_df):
    """Verify TotalPrice == Quantity * UnitPrice exactly to 2 decimal places."""
    expected_total = (cleaned_df["Quantity"] * cleaned_df["UnitPrice"]).round(2)
    diff = (expected_total - cleaned_df["TotalPrice"]).abs()
    assert (diff <= 0.01).all()

def test_end_to_end_cleaning_preserves_row_count(cleaned_df):
    """Verify exactly 1,200 records preserved across pipeline."""
    assert len(cleaned_df) == 1200
    assert len(cleaned_df.columns) == 14
    assert cleaned_df.isnull().sum().sum() == 0
