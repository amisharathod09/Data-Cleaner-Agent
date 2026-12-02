
import pandas as pd


def handle_missing_values(
    dataframe,
    strategy,
    columns=None,
    custom_value=None
):
    """
    Handle missing values without modifying the original DataFrame.

    Supported strategies:
    - drop_rows
    - drop_columns
    - mean
    - median
    - zero
    - mode
    - custom
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot clean an empty dataset.")

    allowed_strategies = [
        "drop_rows",
        "drop_columns",
        "mean",
        "median",
        "zero",
        "mode",
        "custom"
    ]

    if strategy not in allowed_strategies:
        raise ValueError("Invalid missing value strategy.")

    cleaned_data = dataframe.copy(deep=True)

    if columns is None:
        selected_columns = cleaned_data.columns.tolist()
    else:
        if isinstance(columns, str):
            selected_columns = [columns]
        else:
            selected_columns = list(columns)

        invalid_columns = [
            column for column in selected_columns
            if column not in cleaned_data.columns
        ]

        if invalid_columns:
            raise ValueError(
                f"Columns not found: {invalid_columns}"
            )

    missing_before = int(
        cleaned_data[selected_columns].isnull().sum().sum()
    )

    if strategy == "drop_rows":
        cleaned_data = cleaned_data.dropna(
            subset=selected_columns
        )

    elif strategy == "drop_columns":
        cleaned_data = cleaned_data.drop(
            columns=selected_columns
        )

    else:
        for column in selected_columns:

            if cleaned_data[column].isnull().sum() == 0:
                continue

            if strategy in ["mean", "median", "zero"]:
                if not pd.api.types.is_numeric_dtype(
                    cleaned_data[column]
                ):
                    raise ValueError(
                        f"Column '{column}' must be numeric "
                        f"for the '{strategy}' strategy."
                    )

                if strategy == "mean":
                    fill_value = cleaned_data[column].mean()

                elif strategy == "median":
                    fill_value = cleaned_data[column].median()

                else:
                    fill_value = 0

            elif strategy == "mode":
                mode_values = cleaned_data[column].mode()

                if mode_values.empty:
                    continue

                fill_value = mode_values.iloc[0]

            elif strategy == "custom":
                if custom_value is None:
                    raise ValueError(
                        "Please provide a custom fill value."
                    )

                fill_value = custom_value

            cleaned_data[column] = cleaned_data[column].fillna(
                fill_value
            )

    remaining_columns = [
        column for column in selected_columns
        if column in cleaned_data.columns
    ]

    missing_after = int(
        cleaned_data[remaining_columns].isnull().sum().sum()
    )

    values_filled = 0

    if strategy not in ["drop_rows", "drop_columns"]:
        values_filled = missing_before - missing_after

    return {
        "cleaned_data": cleaned_data,
        "missing_before": missing_before,
        "missing_after": missing_after,
        "values_filled": values_filled,
        "rows_removed": len(dataframe) - len(cleaned_data),
        "columns_removed": len(dataframe.columns) - len(cleaned_data.columns)
    }