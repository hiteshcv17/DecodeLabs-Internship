"""
DecodeLabs Data Analytics Project 1
Unit Tests: test_data_integrity.py
Verification of duplicate detection, primary key uniqueness, identifier integrity, and relational logic.
"""

import pytest
import pandas as pd
from src.data_loader import load_raw_data
from src.data_audit import DataAuditor
from src.data_cleaning import DataCleaner

@pytest.fixture
def raw_df():
    return load_raw_data()

@pytest.fixture
def auditor(raw_df):
    return DataAuditor(raw_df)

@pytest.fixture
def cleaner():
    return DataCleaner()

def test_exact_duplicate_rows_zero(auditor):
    """Verify that there are zero exact duplicate rows across all 14 columns."""
    dup_df = auditor.audit_duplicates()
    row_audit = dup_df[dup_df["Audit_Scope"] == "Complete Row"].iloc[0]
    assert row_audit["Duplicate_Count"] == 0
    assert row_audit["Integrity_Status"] == "PASSED"

def test_primary_key_uniqueness(auditor):
    """Verify that OrderID is 100% unique across all 1,200 records."""
    dup_df = auditor.audit_duplicates()
    pk_audit = dup_df[dup_df["Audit_Scope"] == "Primary Key"].iloc[0]
    assert pk_audit["Duplicate_Count"] == 0
    assert pk_audit["Integrity_Status"] == "PASSED"

def test_tracking_number_uniqueness(auditor):
    """Verify that TrackingNumber is 100% unique across all records."""
    dup_df = auditor.audit_duplicates()
    trk_audit = dup_df[dup_df["Audit_Scope"] == "Fulfillment Key"].iloc[0]
    assert trk_audit["Duplicate_Count"] == 0
    assert trk_audit["Integrity_Status"] == "PASSED"

def test_composite_business_key_uniqueness(auditor):
    """Verify that composite key (CustomerID + Date + Product) has zero collisions."""
    dup_df = auditor.audit_duplicates()
    comp_audit = dup_df[dup_df["Audit_Scope"] == "Composite Business Key"].iloc[0]
    assert comp_audit["Duplicate_Count"] == 0
    assert comp_audit["Integrity_Status"] == "PASSED"

def test_identifier_format_and_non_null(auditor):
    """Verify regex patterns and zero nulls for OrderID, CustomerID, and TrackingNumber."""
    id_df = auditor.audit_identifier_integrity()
    assert (id_df["Null_Count"] == 0).all()
    assert (id_df["Format_Violations"] == 0).all()
    assert (id_df["Integrity_Status"] == "PASSED").all()

def test_relational_logic_checks(auditor):
    """Verify calculation consistency and cart bounds."""
    logic_df = auditor.audit_relational_logic()
    assert (logic_df["Violations_Count"] == 0).all()
    assert (logic_df["Integrity_Status"] == "PASSED").all()

def test_deduplicate_records_preserves_clean_data(cleaner, raw_df):
    """Verify deduplicate_records does not delete any records when no duplicates exist."""
    cleaned_df = cleaner.deduplicate_records(raw_df, primary_key="OrderID")
    assert len(cleaned_df) == 1200
    
    # Check change log entry
    log_df = cleaner.get_change_log_df()
    assert len(log_df) == 1
    assert log_df.iloc[0]["Number_of_Affected_Records"] == 0
    assert log_df.iloc[0]["Status"] == "PASSED_VERIFIED"

def test_overall_data_integrity_verification(cleaner, raw_df):
    """Verify the automated overall data integrity check returns PASSED."""
    status = cleaner.verify_data_integrity(raw_df)
    assert status["overall_integrity_status"] == "PASSED"
    assert status["total_records"] == 1200
    assert status["order_id_unique"] is True
    assert status["price_calculation_valid"] is True
