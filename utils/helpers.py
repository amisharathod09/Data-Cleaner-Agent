
import pandas as pd


def format_file_size(size_in_bytes):
    if not isinstance(size_in_bytes, (int, float)) or isinstance(size_in_bytes, bool):
        raise ValueError("File size must be a valid number.")

    if size_in_bytes < 0:
        raise ValueError("File size cannot be negative.")

    if size_in_bytes < 1024:
        return f"{size_in_bytes:.2f} B"

    if size_in_bytes < 1024 ** 2:
        return f"{size_in_bytes / 1024:.2f} KB"

    if size_in_bytes < 1024 ** 3:
        return f"{size_in_bytes / (1024 ** 2):.2f} MB"

    return f"{size_in_bytes / (1024 ** 3):.2f} GB"


def format_number(number):
    if not isinstance(number, (int, float)) or isinstance(number, bool):
        raise ValueError("Input must be a valid number.")

    return f"{number:,.2f}"


def calculate_cleaning_statistics(original_data, cleaned_data):
    if not isinstance(original_data, pd.DataFrame):
        raise TypeError("Original data must be a Pandas DataFrame.")

    if not isinstance(cleaned_data, pd.DataFrame):
        raise TypeError("Cleaned data must be a Pandas DataFrame.")

    if original_data.empty:
        raise ValueError("Original dataset cannot be empty.")

    return {
        "original_rows": len(original_data),
        "cleaned_rows": len(cleaned_data),
        "rows_removed": len(original_data) - len(cleaned_data),
        "original_columns": len(original_data.columns),
        "cleaned_columns": len(cleaned_data.columns),
        "columns_removed": len(original_data.columns) - len(cleaned_data.columns),
        "original_missing_values": int(original_data.isnull().sum().sum()),
        "cleaned_missing_values": int(cleaned_data.isnull().sum().sum()),
        "original_duplicates": int(original_data.duplicated().sum()),
        "cleaned_duplicates": int(cleaned_data.duplicated().sum())
    }


def get_dataset_summary(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot summarize an empty dataset.")

    return {
        "total_rows": len(dataframe),
        "total_columns": len(dataframe.columns),
        "missing_values": int(dataframe.isnull().sum().sum()),
        "duplicate_records": int(dataframe.duplicated().sum()),
        "numeric_columns": len(
            dataframe.select_dtypes(include="number").columns
        ),
        "categorical_columns": len(
            dataframe.select_dtypes(include=["object", "category", "string"]).columns
        )
    }
