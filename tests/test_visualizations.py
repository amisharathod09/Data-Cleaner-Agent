
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.visualizations import (
    create_missing_values_chart,
    create_duplicate_chart,
    create_numeric_distribution_chart,
    create_before_after_chart
)


def create_sample_data():
    return pd.DataFrame({
        "Name": ["Amit", "Neha", "Raj", "Priya", "Amit"],
        "Age": [25, 30, 35, 28, 25],
        "Salary": [30000, 40000, None, 35000, 30000]
    })


def test_missing_values_chart():
    dataframe = create_sample_data()
    result = create_missing_values_chart(dataframe)

    assert isinstance(result, go.Figure)
    print("Missing values chart test passed!")


def test_missing_values_chart_without_missing_data():
    dataframe = pd.DataFrame({
        "Name": ["Amit", "Neha"],
        "Age": [25, 30]
    })

    result = create_missing_values_chart(dataframe)

    assert result is None
    print("No missing values chart test passed!")


def test_duplicate_chart():
    dataframe = create_sample_data()
    result = create_duplicate_chart(dataframe)

    assert isinstance(result, go.Figure)
    print("Duplicate chart test passed!")


def test_numeric_distribution_chart():
    dataframe = create_sample_data()
    result = create_numeric_distribution_chart(dataframe, "Age")

    assert isinstance(result, go.Figure)
    print("Numeric distribution chart test passed!")


def test_before_after_chart():
    original_data = create_sample_data()
    cleaned_data = original_data.copy(deep=True)
    cleaned_data["Salary"] = cleaned_data["Salary"].fillna(
        cleaned_data["Salary"].mean()
    )

    result = create_before_after_chart(
        original_data,
        cleaned_data,
        "Salary"
    )

    assert isinstance(result, go.Figure)
    print("Before and after chart test passed!")


def test_original_data_preservation():
    original_data = create_sample_data()
    original_copy = original_data.copy(deep=True)

    create_missing_values_chart(original_data)
    create_duplicate_chart(original_data)
    create_numeric_distribution_chart(original_data, "Age")

    pd.testing.assert_frame_equal(original_data, original_copy)
    print("Original data preservation test passed!")


if __name__ == "__main__":
    test_missing_values_chart()
    test_missing_values_chart_without_missing_data()
    test_duplicate_chart()
    test_numeric_distribution_chart()
    test_before_after_chart()
    test_original_data_preservation()

    print("\nAll visualization tests passed!")
