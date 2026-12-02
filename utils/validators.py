
import pandas as pd


ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xlsm"}
MAX_FILE_SIZE_MB = 50


def validate_file_extension(file_name):
    if not isinstance(file_name, str) or not file_name.strip():
        raise ValueError("Please provide a valid file name.")

    extension = "." + file_name.rsplit(".", 1)[-1].lower() if "." in file_name else ""

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError(
            "Unsupported file format. Please upload CSV or Excel (.xlsx, .xlsm)."
        )

    return True


def validate_file_size(file_size, max_size_mb=MAX_FILE_SIZE_MB):
    if not isinstance(file_size, (int, float)) or isinstance(file_size, bool):
        raise ValueError("File size must be a valid number.")

    if file_size <= 0:
        raise ValueError("File is empty.")

    if max_size_mb <= 0:
        raise ValueError("Maximum file size must be greater than zero.")

    max_size_bytes = max_size_mb * 1024 * 1024

    if file_size > max_size_bytes:
        raise ValueError(
            f"File size exceeds the maximum limit of {max_size_mb} MB."
        )

    return True


def validate_dataframe(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Dataset is empty. Please upload a dataset containing data.")

    if len(dataframe.columns) == 0:
        raise ValueError("Dataset must contain at least one column.")

    if not dataframe.columns.is_unique:
        raise ValueError("Dataset contains duplicate column names.")

    return True
