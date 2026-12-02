
import pandas as pd


def detect_duplicates(dataframe, subset=None):
    """
    Detect duplicate records without modifying the original DataFrame.

    Args:
        dataframe: Input Pandas DataFrame.
        subset: Optional list of columns to check for duplicates.

    Returns:
        Dictionary containing duplicate information and preview.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot check duplicates in an empty dataset.")

    if subset is not None:
        if isinstance(subset, str):
            subset = [subset]
        else:
            subset = list(subset)

        invalid_columns = [
            column for column in subset
            if column not in dataframe.columns
        ]

        if invalid_columns:
            raise ValueError(
                f"Columns not found: {invalid_columns}"
            )

    duplicate_mask = dataframe.duplicated(
        subset=subset,
        keep="first"
    )

    duplicate_preview = dataframe.loc[
        duplicate_mask
    ].copy()

    return {
        "duplicate_count": int(duplicate_mask.sum()),
        "duplicate_preview": duplicate_preview,
        "has_duplicates": bool(duplicate_mask.any())
    }


def remove_duplicates(dataframe, subset=None, keep="first"):
    """
    Remove duplicate records only when explicitly requested.

    The original DataFrame remains unchanged.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot remove duplicates from an empty dataset.")

    if keep not in ["first", "last", False]:
        raise ValueError("Invalid keep option.")

    if subset is not None:
        if isinstance(subset, str):
            subset = [subset]
        else:
            subset = list(subset)

        invalid_columns = [
            column for column in subset
            if column not in dataframe.columns
        ]

        if invalid_columns:
            raise ValueError(
                f"Columns not found: {invalid_columns}"
            )

    cleaned_data = dataframe.drop_duplicates(
        subset=subset,
        keep=keep
    ).copy()

    rows_removed = len(dataframe) - len(cleaned_data)

    return {
        "cleaned_data": cleaned_data,
        "original_rows": len(dataframe),
        "final_rows": len(cleaned_data),
        "duplicates_removed": rows_removed
    }
