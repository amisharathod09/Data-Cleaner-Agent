
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from modules.data_profiler import profile_dataset


def test_data_profiler():

    sample_data = pd.DataFrame({
        "Name": ["Amisha", "Rahul", "Amisha", "Priya"],
        "Age": [22, 24, 22, None],
        "City": ["Pune", "Mumbai", "Pune", "Delhi"]
    })

    profile = profile_dataset(sample_data)

    # Check total rows and columns
    assert profile["total_rows"] == 4
    assert profile["total_columns"] == 3

    # Check duplicate records
    assert profile["duplicate_records"] == 1

    # Check missing values
    age_information = profile["column_information"]

    age_missing = age_information.loc[
        age_information["Column Name"] == "Age",
        "Missing Values"
    ].iloc[0]

    assert age_missing == 1

    # Check numeric summary
    assert "Age" in profile["numeric_summary"].columns

    # Check categorical summary
    assert "Name" in profile["categorical_summary"]
    assert "City" in profile["categorical_summary"]

    print("Row and column count test passed!")
    print("Duplicate detection test passed!")
    print("Missing value test passed!")
    print("Numeric summary test passed!")
    print("Categorical summary test passed!")


if __name__ == "__main__":
    test_data_profiler()
    print("\nAll data profiler tests passed!")
