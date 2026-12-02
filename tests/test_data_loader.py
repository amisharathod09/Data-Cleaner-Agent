

import sys
from pathlib import Path

import pandas as pd
from io import BytesIO

# Add the project root directory to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.data_loader import load_dataset


class MockUploadedFile:
    def __init__(self, name, content):
        self.name = name
        self.content = content

    def getvalue(self):
        return self.content


def test_csv_loading():
    csv_content = b"Name,Age,City\nAmisha,22,Pune\nRahul,24,Mumbai"

    uploaded_file = MockUploadedFile(
        "sample.csv",
        csv_content
    )

    dataframe = load_dataset(uploaded_file)

    assert dataframe.shape == (2, 3)
    assert dataframe.iloc[0]["Name"] == "Amisha"

    print("CSV loading test passed!")


def test_excel_loading():
    excel_buffer = BytesIO()

    sample_data = pd.DataFrame({
        "Name": ["Amisha", "Rahul"],
        "Age": [22, 24],
        "City": ["Pune", "Mumbai"]
    })

    sample_data.to_excel(excel_buffer, index=False)

    uploaded_file = MockUploadedFile(
        "sample.xlsx",
        excel_buffer.getvalue()
    )

    dataframe = load_dataset(uploaded_file)

    assert dataframe.shape == (2, 3)
    assert dataframe.iloc[1]["City"] == "Mumbai"

    print("Excel loading test passed!")


if __name__ == "__main__":
    test_csv_loading()
    test_excel_loading()

    print("\nAll data loader tests passed!")
