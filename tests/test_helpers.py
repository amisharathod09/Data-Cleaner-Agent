
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from utils.helpers import (
    format_file_size,
    format_number,
    calculate_cleaning_statistics,
    get_dataset_summary
)


def create_sample_data():
    original_data = pd.DataFrame({
        "Name": ["Amit", "Neha", "Raj", "Amit"],
        "Age": [25, 30, None, 25],
        "Salary": [30000, 40000, 35000, 30000]
    })

    cleaned_data = pd.DataFrame({
        "Name": ["Amit", "Neha", "Raj"],
        "Age": [25, 30, 27],
        "Salary": [30000, 40000, 35000]
    })

    return original_data, cleaned_data


def test_file_size_formatting():
    assert format_file_size(500) == "500.00 B"
    assert format_file_size(2048) == "2.00 KB"
    assert format_file_size(1048576) == "1.00 MB"

    print("File size formatting test passed!")


def test_number_formatting():
    assert format_number(1234567.89) == "1,234,567.89"
    assert format_number(500) == "500.00"

    print("Number formatting test passed!")


def test_cleaning_statistics():
    original_data, cleaned_data = create_sample_data()

    result = calculate_cleaning_statistics(
        original_data,
        cleaned_data
    )

    assert result["original_rows"] == 4
    assert result["cleaned_rows"] == 3
    assert result["rows_removed"] == 1
    assert result["original_columns"] == 3
    assert result["original_missing_values"] == 1

    print("Cleaning statistics test passed!")


def test_dataset_summary():
    original_data, _ = create_sample_data()

    result = get_dataset_summary(original_data)

    assert result["total_rows"] == 4
    assert result["total_columns"] == 3
    assert result["missing_values"] == 1
    assert result["duplicate_records"] == 1
    assert result["numeric_columns"] == 2
    assert result["categorical_columns"] == 1

    print("Dataset summary test passed!")


if __name__ == "__main__":
    test_file_size_formatting()
    test_number_formatting()
    test_cleaning_statistics()
    test_dataset_summary()

    print("\nAll helper tests passed!")
