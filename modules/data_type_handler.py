
import pandas as pd


def convert_column_type(dataframe, column, target_type, date_format=None):
    """
    Convert a DataFrame column to a selected data type.

    Supported types:
    - integer
    - float
    - string
    - date
    - datetime

    The original DataFrame remains unchanged.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot convert an empty dataset.")

    if column not in dataframe.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    allowed_types = [
        "integer",
        "float",
        "string",
        "date",
        "datetime"
    ]

    if target_type not in allowed_types:
        raise ValueError("Unsupported target data type.")

    cleaned_data = dataframe.copy(deep=True)

    original_values = cleaned_data[column].copy()

    try:
        if target_type == "integer":
            converted_values = pd.to_numeric(
                original_values,
                errors="coerce"
            )

            invalid_mask = (
                original_values.notna() &
                converted_values.isna()
            )

            # Reject non-whole numeric values instead of silently truncating.
            fractional_mask = (
                converted_values.notna() &
                (converted_values % 1 != 0)
            )

            invalid_mask = invalid_mask | fractional_mask

            converted_values = converted_values.mask(
                fractional_mask
            )

            cleaned_data[column] = converted_values.astype("Int64")

        elif target_type == "float":
            converted_values = pd.to_numeric(
                original_values,
                errors="coerce"
            ).astype("float64")

            invalid_mask = (
                original_values.notna() &
                converted_values.isna()
            )

            cleaned_data[column] = converted_values

        elif target_type == "string":
            converted_values = original_values.astype("string")

            invalid_mask = pd.Series(
                False,
                index=original_values.index
            )

            cleaned_data[column] = converted_values

        elif target_type in ["date", "datetime"]:
            converted_values = pd.to_datetime(
                original_values,
                format=date_format,
                errors="coerce"
            )

            invalid_mask = (
                original_values.notna() &
                converted_values.isna()
            )

            if target_type == "date":
                cleaned_data[column] = converted_values.dt.date
            else:
                cleaned_data[column] = converted_values

    except Exception as error:
        raise ValueError(
            f"Conversion failed: {error}"
        ) from error

    failed_count = int(invalid_mask.sum())

    return {
        "cleaned_data": cleaned_data,
        "column": column,
        "target_type": target_type,
        "failed_conversions": failed_count,
        "successful_conversions": int(
            original_values.notna().sum() - failed_count
        ),
        "original_dtype": str(dataframe[column].dtype),
        "new_dtype": str(cleaned_data[column].dtype)
    }
