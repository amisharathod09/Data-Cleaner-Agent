
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.duplicate_handler import (
    detect_duplicates,
    remove_duplicates
)


def create_sample_data():
    return pd.DataFrame({
        "Name": ["Amisha", "Rahul", "Amisha", "Priya", "Rahul"],
        "Age": [22, 24, 22, 26, 24],
        "City": ["Pune", "Mumbai", "Pune", "Delhi", "Mumbai"]
    })


def test_duplicate_detection():
    original = create_sample_data()

    result = detect_duplicates(original)

    assert result["duplicate_count"] == 2
    assert result["has_duplicates"] is True
    assert len(result["duplicate_preview"]) == 2

    print("Duplicate detection test passed!")


def test_duplicate_removal():
    original = create_sample_data()

    result = remove_duplicates(original)

    assert result["original_rows"] == 5
    assert result["final_rows"] == 3
    assert result["duplicates_removed"] == 2

    print("Duplicate removal test passed!")


def test_original_data_preservation():
    original = create_sample_data()
    original_copy = original.copy(deep=True)

    detect_duplicates(original)
    remove_duplicates(original)

    pd.testing.assert_frame_equal(original, original_copy)

    print("Original data preservation test passed!")


def test_subset_duplicate_detection():
    original = create_sample_data()

    result = detect_duplicates(
        original,
        subset=["Name"]
    )

    assert result["duplicate_count"] == 2

    print("Selected column duplicate detection test passed!")


def test_keep_last():
    original = create_sample_data()

    result = remove_duplicates(
        original,
        keep="last"
    )

    assert result["final_rows"] == 3
    assert result["duplicates_removed"] == 2

    print("Keep last record test passed!")


if __name__ == "__main__":
    test_duplicate_detection()
    test_duplicate_removal()
    test_original_data_preservation()
    test_subset_duplicate_detection()
    test_keep_last()

    print("\nAll duplicate handler tests passed!")
