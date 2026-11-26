"""
DecodeLabs Data Analytics Project 1
Automated Data Quality & Regression Test Suite: test_data_quality.py
Enforcing mandatory DecodeLabs requirements:
1. Zero duplicate IDs.
2. Zero incorrectly formatted dates.
3. 100% mathematical and record integrity.
"""

from pathlib import Path
import pytest
import pandas as pd
import numpy as np

from src.data_loader import load_raw_data
from src.data_validation import DataValidator

@pytest.fixture
def raw_df():
    return load_raw_data()

@pytest.fixture
def cleaned_df():
    cleaned_csv = Path("data/cleaned/cleaned_ecommerce_data.csv")
    assert cleaned_csv.exists(), f"Cleaned dataset missing at {cleaned_csv}!"
    return pd.read_csv(cleaned_csv)

@pytest.fixture
def validator(cleaned_df, raw_df):
    return DataValidator(cleaned_df, raw_df)

# ==============================================================================
# MANDATORY DECODELABS PPT REQUIREMENTS
# ==============================================================================

def test_mandatory_zero_duplicate_order_ids(cleaned_df):
    """
    Mandatory PPT Condition 1: Zero duplicate IDs.
    Asserts OrderID has exactly zero duplicates across all records.
    """
    duplicate_count = cleaned_df["OrderID"].duplicated().sum()
    assert duplicate_count == 0, f"FAILED: Detected {duplicate_count} duplicate OrderIDs!"
    assert cleaned_df["OrderID"].nunique() == len(cleaned_df) == 1200

def test_mandatory_zero_incorrectly_formatted_dates(cleaned_df):
    """
    Mandatory PPT Condition 2: Zero incorrectly formatted dates.
    Asserts 100% of exported dates strictly conform to ISO YYYY-MM-DD.
    """
    date_series = cleaned_df["Date"].astype(str)
    iso_pattern = r"^\d{4}-\d{2}-\d{2}$"
    non_conforming_dates = (~date_series.str.match(iso_pattern)).sum()
    assert non_conforming_dates == 0, f"FAILED: Detected {non_conforming_dates} non-ISO dates!"

# ==============================================================================
# IDENTIFIER & MISSING VALUE VERIFICATION
# ==============================================================================

def test_zero_null_order_ids_and_format(cleaned_df):
    r"""Verify primary key has zero nulls and matches standard regex ^ORD\d{6}$."""
    assert cleaned_df["OrderID"].isnull().sum() == 0
    assert cleaned_df["OrderID"].str.match(r"^ORD\d{6}$").all()

def test_zero_invalid_or_missing_dates(cleaned_df):
    """Verify no null dates and all dates parse as valid Gregorian calendar days."""
    assert cleaned_df["Date"].isnull().sum() == 0
    parsed = pd.to_datetime(cleaned_df["Date"], errors="coerce")
    assert parsed.isnull().sum() == 0

def test_zero_remaining_missing_values(cleaned_df):
    """Verify zero unhandled missing or null values remain across all columns."""
    assert cleaned_df.isnull().sum().sum() == 0

# ==============================================================================
# NUMERICAL & FINANCIAL LOGIC VERIFICATION
# ==============================================================================

def test_numerical_data_types(cleaned_df):
    """Verify exact integer and floating-point data types."""
    assert np.issubdtype(cleaned_df["Quantity"].dtype, np.integer)
    assert np.issubdtype(cleaned_df["ItemsInCart"].dtype, np.integer)
    assert np.issubdtype(cleaned_df["UnitPrice"].dtype, np.floating)
    assert np.issubdtype(cleaned_df["TotalPrice"].dtype, np.floating)

def test_numerical_boundaries_and_cart_bounds(cleaned_df):
    """Verify non-negative prices, quantities, and logical cart bounds."""
    assert (cleaned_df["Quantity"] > 0).all()
    assert (cleaned_df["Quantity"] <= 5).all()
    assert (cleaned_df["UnitPrice"] > 0).all()
    assert (cleaned_df["TotalPrice"] > 0).all()
    assert (cleaned_df["ItemsInCart"] >= cleaned_df["Quantity"]).all()

def test_total_price_calculation_consistency(cleaned_df):
    """Verify TotalPrice == Quantity * UnitPrice across 100% of records."""
    expected_totals = (cleaned_df["Quantity"] * cleaned_df["UnitPrice"]).round(2)
    discrepancies = (expected_totals - cleaned_df["TotalPrice"].round(2)).abs()
    assert (discrepancies <= 0.01).all()

# ==============================================================================
# RECORD COUNT PRESERVATION & DATA LOSS AUDIT
# ==============================================================================

def test_zero_duplicate_complete_rows(cleaned_df):
    """Verify zero identical rows exist across all 14 columns."""
    assert cleaned_df.duplicated().sum() == 0

def test_record_count_preservation(cleaned_df, raw_df):
    """Verify exactly 1,200 records preserved with zero unexplained drops."""
    assert len(cleaned_df) == len(raw_df) == 1200
    assert len(cleaned_df.columns) == len(raw_df.columns) == 14

def test_validator_all_checks_pass(validator):
    """Verify that DataValidator.run_all_checks() yields 100% PASS."""
    results_df = validator.run_all_checks()
    assert len(results_df) >= 10
    failures = results_df[results_df["Status"] != "PASS"]
    assert len(failures) == 0, f"Validator found failures:\n{failures[['Check_Name', 'Actual_Result']]}"
