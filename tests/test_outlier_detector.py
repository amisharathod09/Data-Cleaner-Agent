
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.outlier_detector import (
    detect_outliers,
    handle_outliers
)


def create_sample_data():
    return pd.DataFrame({
        "Age": [20, 21, 22, 23, 24, 25, 26, 27, 28, 100]
    })


def test_outlier_detection():
    original = create_sample_data()

    result = detect_outliers(
        original,
        "Age"
    )

    assert result["outlier_count"] == 1

    print("Outlier detection test passed!")


def test_iqr_calculation():
    original = create_sample_data()

    result = detect_outliers(
        original,
        "Age"
    )

    assert result["iqr"] == 4.5
    assert result["lower_bound"] == 15.5
    assert result["upper_bound"] == 33.5

    print("IQR calculation test passed!")


def test_outlier_removal():
    original = create_sample_data()

    result = handle_outliers(
        original,
        "Age",
        method="remove"
    )

    assert len(result["cleaned_data"]) == 9
    assert result["rows_removed"] == 1

    print("Outlier removal test passed!")


def test_outlier_capping():
    original = create_sample_data()

    result = handle_outliers(
        original,
        "Age",
        method="cap"
    )

    assert result["cleaned_data"]["Age"].max() == 33.5
    assert result["rows_removed"] == 0

    print("Outlier capping test passed!")


def test_original_data_preservation():
    original = create_sample_data()
    original_copy = original.copy(deep=True)

    detect_outliers(original, "Age")

    handle_outliers(
        original,
        "Age",
        method="remove"
    )

    pd.testing.assert_frame_equal(original, original_copy)

    print("Original data preservation test passed!")


def test_outlier_preview():
    original = create_sample_data()

    result = detect_outliers(
        original,
        "Age"
    )

    assert len(result["outlier_preview"]) == 1
    assert result["outlier_preview"]["Age"].iloc[0] == 100

    print("Outlier preview test passed!")


if __name__ == "__main__":
    test_outlier_detection()
    test_iqr_calculation()
    test_outlier_removal()
    test_outlier_capping()
    test_original_data_preservation()
    test_outlier_preview()

    print("\nAll outlier detector tests passed!")
