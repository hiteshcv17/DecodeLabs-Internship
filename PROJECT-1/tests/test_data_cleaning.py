"""
DecodeLabs Data Analytics Project 1
Unit Tests: test_data_cleaning.py
Verification of strategic missing-value handling, change logging, and row preservation.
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

def test_raw_dataset_integrity(raw_df):
    """Assert raw dataset dimensions and empirical facts."""
    assert len(raw_df) == 1200
    assert len(raw_df.columns) == 14
    assert raw_df["CouponCode"].isnull().sum() == 309
    # Ensure no other column has missing values
    non_coupon_cols = [c for c in raw_df.columns if c != "CouponCode"]
    assert raw_df[non_coupon_cols].isnull().sum().sum() == 0

def test_missing_value_analysis(cleaner, raw_df):
    """Verify missing value analysis output schema and metrics."""
    analysis_df = cleaner.analyze_missing_values(raw_df)
    assert len(analysis_df) == 14
    coupon_row = analysis_df[analysis_df["Column"] == "CouponCode"].iloc[0]
    assert coupon_row["Missing_Count"] == 309
    assert coupon_row["Missing_Percentage"] == 25.75

def test_strategic_imputation_preserves_records(cleaner, raw_df):
    """Verify that imputation does not delete any rows and resolves nulls."""
    cleaned_df = cleaner.impute_missing_values(raw_df, coupon_strategy="PRESERVE_UNCERTAINTY")
    
    # 1. Assert row count preserved
    assert len(cleaned_df) == len(raw_df) == 1200
    
    # 2. Assert zero missing values remain
    assert cleaned_df.isnull().sum().sum() == 0
    
    # 3. Assert CouponCode received correct label
    assert (cleaned_df["CouponCode"] == "Not Provided / No Coupon").sum() == 309
    
    # 4. Assert existing coupon codes were NOT overwritten
    assert (cleaned_df["CouponCode"] == "FREESHIP").sum() == 313
    assert (cleaned_df["CouponCode"] == "WINTER15").sum() == 292
    assert (cleaned_df["CouponCode"] == "SAVE10").sum() == 286

def test_cleaning_change_log_structure(cleaner, raw_df):
    """Verify change log contents and metadata schema."""
    cleaner.impute_missing_values(raw_df, coupon_strategy="PRESERVE_UNCERTAINTY")
    log_df = cleaner.get_change_log_df()
    
    expected_cols = [
        "Change_ID", "Column_Name", "Original_Condition",
        "Cleaning_Operation", "Number_of_Affected_Records",
        "Reason_for_Operation", "Status"
    ]
    assert list(log_df.columns) == expected_cols
    assert len(log_df) >= 1
    assert log_df.iloc[0]["Number_of_Affected_Records"] == 309
    assert log_df.iloc[0]["Status"] == "COMPLETED"
