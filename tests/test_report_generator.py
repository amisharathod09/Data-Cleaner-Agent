
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.report_generator import (
    generate_cleaning_report,
    format_cleaning_report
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


def test_report_generation():
    original_data, cleaned_data = create_sample_data()

    report = generate_cleaning_report(
        original_data,
        cleaned_data,
        ["Filled missing Age values", "Removed duplicate records"]
    )

    assert report["original_dataset"]["total_rows"] == 4
    assert report["final_dataset"]["total_rows"] == 3
    assert report["cleaning_summary"]["rows_removed"] == 1

    print("Report generation test passed!")


def test_missing_values_comparison():
    original_data, cleaned_data = create_sample_data()

    report = generate_cleaning_report(original_data, cleaned_data)

    assert report["cleaning_summary"]["missing_values_before"] == 1
    assert report["cleaning_summary"]["missing_values_after"] == 0
    assert report["cleaning_summary"]["missing_values_reduced"] == 1

    print("Missing values comparison test passed!")


def test_duplicate_comparison():
    original_data, cleaned_data = create_sample_data()

    report = generate_cleaning_report(original_data, cleaned_data)

    assert report["cleaning_summary"]["duplicates_before"] == 1
    assert report["cleaning_summary"]["duplicates_after"] == 0
    assert report["cleaning_summary"]["duplicates_removed"] == 1

    print("Duplicate comparison test passed!")


def test_cleaning_actions():
    original_data, cleaned_data = create_sample_data()

    actions = [
        "Filled missing values",
        "Removed duplicate records"
    ]

    report = generate_cleaning_report(
        original_data,
        cleaned_data,
        actions
    )

    assert report["cleaning_actions"] == actions

    print("Cleaning actions test passed!")


def test_report_formatting():
    original_data, cleaned_data = create_sample_data()

    report = generate_cleaning_report(
        original_data,
        cleaned_data,
        ["Filled missing values"]
    )

    formatted_report = format_cleaning_report(report)

    assert isinstance(formatted_report, str)
    assert "Data Cleaning Report" in formatted_report
    assert "ORIGINAL DATASET" in formatted_report
    assert "FINAL DATASET" in formatted_report

    print("Report formatting test passed!")


if __name__ == "__main__":
    test_report_generation()
    test_missing_values_comparison()
    test_duplicate_comparison()
    test_cleaning_actions()
    test_report_formatting()

    print("\nAll report generator tests passed!")
