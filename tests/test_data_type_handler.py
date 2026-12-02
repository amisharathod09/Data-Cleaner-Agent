
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.data_type_handler import convert_column_type


def create_sample_data():
    return pd.DataFrame({
        "Age": ["22", "24", "26"],
        "Salary": ["25000.50", "30000.75", "28000.00"],
        "Name": ["Amisha", "Rahul", "Priya"],
        "Date": ["2026-01-10", "2026-02-15", "2026-03-20"],
        "InvalidAge": ["22", "abc", "25.5"]
    })


def test_integer_conversion():
    original = create_sample_data()

    result = convert_column_type(
        original,
        "Age",
        "integer"
    )

    assert str(result["cleaned_data"]["Age"].dtype) == "Int64"
    assert result["failed_conversions"] == 0

    print("Integer conversion test passed!")


def test_float_conversion():
    original = create_sample_data()

    result = convert_column_type(
        original,
        "Salary",
        "float"
    )

    assert pd.api.types.is_float_dtype(
        result["cleaned_data"]["Salary"]
    )

    print("Float conversion test passed!")


def test_string_conversion():
    original = create_sample_data()

    result = convert_column_type(
        original,
        "Age",
        "string"
    )

    assert str(result["cleaned_data"]["Age"].dtype) == "string"

    print("String conversion test passed!")


def test_date_conversion():
    original = create_sample_data()

    result = convert_column_type(
        original,
        "Date",
        "date"
    )

    assert result["cleaned_data"]["Date"].iloc[0].year == 2026

    print("Date conversion test passed!")


def test_datetime_conversion():
    original = create_sample_data()

    result = convert_column_type(
        original,
        "Date",
        "datetime"
    )

    assert pd.api.types.is_datetime64_any_dtype(
        result["cleaned_data"]["Date"]
    )

    print("Datetime conversion test passed!")


def test_failed_conversion_reporting():
    original = create_sample_data()

    result = convert_column_type(
        original,
        "InvalidAge",
        "integer"
    )

    assert result["failed_conversions"] == 2

    print("Failed conversion reporting test passed!")


def test_original_data_preservation():
    original = create_sample_data()
    original_copy = original.copy(deep=True)

    convert_column_type(
        original,
        "Age",
        "integer"
    )

    pd.testing.assert_frame_equal(original, original_copy)

    print("Original data preservation test passed!")


if __name__ == "__main__":
    test_integer_conversion()
    test_float_conversion()
    test_string_conversion()
    test_date_conversion()
    test_datetime_conversion()
    test_failed_conversion_reporting()
    test_original_data_preservation()

    print("\nAll data type handler tests passed!")
