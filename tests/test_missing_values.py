
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.missing_values import handle_missing_values


def create_sample_data():
    return pd.DataFrame({
        "Name": ["Amisha", "Rahul", None, "Priya"],
        "Age": [22, None, 24, 26],
        "City": ["Pune", "Mumbai", "Pune", None]
    })


def test_mean_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="mean",
        columns=["Age"]
    )

    assert result["missing_before"] == 1
    assert result["missing_after"] == 0
    assert result["values_filled"] == 1
    assert original["Age"].isnull().sum() == 1

    print("Mean filling test passed!")


def test_median_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="median",
        columns=["Age"]
    )

    assert result["missing_after"] == 0

    print("Median filling test passed!")


def test_zero_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="zero",
        columns=["Age"]
    )

    assert result["cleaned_data"]["Age"].iloc[1] == 0

    print("Zero filling test passed!")


def test_mode_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="mode",
        columns=["City"]
    )

    assert result["missing_after"] == 0

    print("Mode filling test passed!")


def test_custom_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="custom",
        columns=["Name"],
        custom_value="Unknown"
    )

    assert result["cleaned_data"]["Name"].iloc[2] == "Unknown"

    print("Custom filling test passed!")


def test_drop_rows_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="drop_rows"
    )

    assert len(result["cleaned_data"]) == 1
    assert result["rows_removed"] == 3
    assert result["values_filled"] == 0

    print("Drop rows test passed!")


def test_drop_columns_strategy():
    original = create_sample_data()

    result = handle_missing_values(
        original,
        strategy="drop_columns",
        columns=["City"]
    )

    assert "City" not in result["cleaned_data"].columns
    assert result["columns_removed"] == 1
    assert result["values_filled"] == 0

    print("Drop columns test passed!")


if __name__ == "__main__":
    test_mean_strategy()
    test_median_strategy()
    test_zero_strategy()
    test_mode_strategy()
    test_custom_strategy()
    test_drop_rows_strategy()
    test_drop_columns_strategy()

    print("\nAll missing values tests passed!")
