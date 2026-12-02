
import sys
from pathlib import Path
from io import BytesIO

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.data_exporter import export_to_csv, export_to_excel


def create_sample_data():
    return pd.DataFrame({
        "Name": ["Amit", "Neha", "Raj"],
        "Age": [25, 30, 35],
        "Salary": [30000.5, 40000.0, 35000.75]
    })


def test_csv_export():
    dataframe = create_sample_data()

    result = export_to_csv(dataframe)

    assert isinstance(result, bytes)
    assert b"Name,Age,Salary" in result

    print("CSV export test passed!")


def test_excel_export():
    dataframe = create_sample_data()

    result = export_to_excel(dataframe)

    assert isinstance(result, bytes)
    assert len(result) > 0

    print("Excel export test passed!")


def test_csv_data_preservation():
    dataframe = create_sample_data()
    original_copy = dataframe.copy(deep=True)

    result = export_to_csv(dataframe)
    restored_data = pd.read_csv(BytesIO(result))

    pd.testing.assert_frame_equal(dataframe, restored_data)

    pd.testing.assert_frame_equal(dataframe, original_copy)

    print("CSV data preservation test passed!")


def test_excel_data_preservation():
    dataframe = create_sample_data()
    original_copy = dataframe.copy(deep=True)

    result = export_to_excel(dataframe)
    restored_data = pd.read_excel(BytesIO(result), engine="openpyxl")

    pd.testing.assert_frame_equal(dataframe, restored_data)

    pd.testing.assert_frame_equal(dataframe, original_copy)

    print("Excel data preservation test passed!")


if __name__ == "__main__":
    test_csv_export()
    test_excel_export()
    test_csv_data_preservation()
    test_excel_data_preservation()

    print("\nAll data exporter tests passed!")
