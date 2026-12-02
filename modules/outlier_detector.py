
import pandas as pd


def detect_outliers(dataframe, column, multiplier=1.5):
    """
    Detect outliers in a numeric column using the IQR method.

    The original DataFrame remains unchanged.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot detect outliers in an empty dataset.")

    if column not in dataframe.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(dataframe[column]):
        raise ValueError(
            f"Column '{column}' must contain numeric data."
        )

    if not isinstance(multiplier, (int, float)) or isinstance(multiplier, bool):
        raise ValueError("Multiplier must be a positive number.")

    if multiplier <= 0:
        raise ValueError("Multiplier must be greater than zero.")

    values = dataframe[column].dropna()

    if values.empty:
        raise ValueError(
            f"Column '{column}' contains no numeric values."
        )

    # Calculate quartiles
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)

    # Calculate interquartile range
    iqr = q3 - q1

    # Calculate boundaries
    lower_bound = q1 - (multiplier * iqr)
    upper_bound = q3 + (multiplier * iqr)

    # Identify outliers
    outlier_mask = (
        (dataframe[column] < lower_bound) |
        (dataframe[column] > upper_bound)
    )

    outlier_preview = dataframe.loc[
        outlier_mask
    ].copy()

    return {
        "column": column,
        "q1": q1,
        "q3": q3,
        "iqr": iqr,
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
        "outlier_count": int(outlier_mask.sum()),
        "outlier_percentage": round(
            (outlier_mask.sum() / len(values)) * 100, 2
        ),
        "outlier_preview": outlier_preview
    }


def handle_outliers(dataframe, column, method, multiplier=1.5):
    """
    Handle detected outliers using removal or capping.

    This function only creates a cleaned copy.
    The original DataFrame remains unchanged.

    Supported methods:
    - remove
    - cap
    """

    detection = detect_outliers(
        dataframe,
        column,
        multiplier
    )

    cleaned_data = dataframe.copy(deep=True)

    lower_bound = detection["lower_bound"]
    upper_bound = detection["upper_bound"]

    if method == "remove":
        outlier_mask = (
            (cleaned_data[column] < lower_bound) |
            (cleaned_data[column] > upper_bound)
        )

        cleaned_data = cleaned_data.loc[
            ~outlier_mask
        ].copy()

    elif method == "cap":
        cleaned_data[column] = cleaned_data[column].clip(
            lower=lower_bound,
            upper=upper_bound
        )

    else:
        raise ValueError(
            "Invalid method. Choose 'remove' or 'cap'."
        )

    return {
        "cleaned_data": cleaned_data,
        "outliers_detected": detection["outlier_count"],
        "rows_removed": len(dataframe) - len(cleaned_data),
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
        "method": method
    }
