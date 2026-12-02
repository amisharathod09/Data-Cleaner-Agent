
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from utils.validators import (
    validate_file_extension,
    validate_file_size,
    validate_dataframe
)


def test_valid_file_extensions():
    assert validate_file_extension("data.csv") is True
    assert validate_file_extension("data.xlsx") is True
    assert validate_file_extension("data.xlsm") is True

    print("Valid file extensions test passed!")


def test_invalid_file_extension():
    try:
        validate_file_extension("data.txt")
        assert False, "Expected ValueError for unsupported extension."
    except ValueError:
        print("Invalid file extension test passed!")


def test_valid_file_size():
    assert validate_file_size(1024) is True
    assert validate_file_size(1024 * 1024) is True

    print("Valid file size test passed!")


def test_empty_file_size():
    try:
        validate_file_size(0)
        assert False, "Expected ValueError for empty file."
    except ValueError:
        print("Empty file size test passed!")


def test_file_size_limit():
    try:
        validate_file_size(51 * 1024 * 1024)
        assert False, "Expected ValueError for oversized file."
    except ValueError:
        print("File size limit test passed!")


def test_valid_dataframe():
    dataframe = pd.DataFrame({
        "Name": ["Amit", "Neha"],
        "Age": [25, 30]
    })

    assert validate_dataframe(dataframe) is True

    print("Valid DataFrame test passed!")


def test_empty_dataframe():
    dataframe = pd.DataFrame()

    try:
        validate_dataframe(dataframe)
        assert False, "Expected ValueError for empty DataFrame."
    except ValueError:
        print("Empty DataFrame test passed!")


def test_invalid_dataframe():
    try:
        validate_dataframe(["Amit", "Neha"])
        assert False, "Expected TypeError for invalid input."
    except TypeError:
        print("Invalid DataFrame test passed!")


def test_duplicate_column_names():
    dataframe = pd.DataFrame(
        [[25, 30]],
        columns=["Age", "Age"]
    )

    try:
        validate_dataframe(dataframe)
        assert False, "Expected ValueError for duplicate column names."
    except ValueError:
        print("Duplicate column names test passed!")


if __name__ == "__main__":
    test_valid_file_extensions()
    test_invalid_file_extension()
    test_valid_file_size()
    test_empty_file_size()
    test_file_size_limit()
    test_valid_dataframe()
    test_empty_dataframe()
    test_invalid_dataframe()
    test_duplicate_column_names()

    print("\nAll validator tests passed!")
