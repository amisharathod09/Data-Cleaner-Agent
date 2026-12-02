
import pandas as pd


def profile_dataset(dataframe):
    """
    Analyze a DataFrame and return a data quality profile.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot profile an empty dataset.")

    # Basic dataset information
    total_rows = len(dataframe)
    total_columns = len(dataframe.columns)

    # Missing values
    missing_values = dataframe.isnull().sum()

    missing_percentage = (
        (missing_values / total_rows) * 100
    ).round(2)

    # Duplicate records
    duplicate_records = int(dataframe.duplicated().sum())

    # Unique values
    unique_values = dataframe.nunique(dropna=True)

    # Column information
    column_information = pd.DataFrame({
        "Column Name": dataframe.columns,
        "Data Type": dataframe.dtypes.astype(str).values,
        "Missing Values": missing_values.values,
        "Missing Percentage (%)": missing_percentage.values,
        "Unique Values": unique_values.values
    })

    # Numeric statistics
    numeric_columns = dataframe.select_dtypes(include="number")

    if not numeric_columns.empty:
        numeric_summary = numeric_columns.describe().round(2)
    else:
        numeric_summary = pd.DataFrame()

    # Categorical summaries
    categorical_columns = dataframe.select_dtypes(
        include=["object", "category", "string"]
    )

    categorical_summary = {}

    for column in categorical_columns.columns:
        categorical_summary[column] = {
            "Unique Values": int(dataframe[column].nunique()),
            "Most Frequent Value": (
                dataframe[column].mode().iloc[0]
                if not dataframe[column].mode().empty
                else None
            ),
            "Most Frequent Count": int(
                dataframe[column].value_counts().iloc[0]
            ) if not dataframe[column].value_counts().empty else 0
        }

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "duplicate_records": duplicate_records,
        "column_information": column_information,
        "numeric_summary": numeric_summary,
        "categorical_summary": categorical_summary
    }
