
import pandas as pd
import plotly.express as px


def create_missing_values_chart(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot visualize an empty dataset.")

    missing_counts = dataframe.isnull().sum()
    missing_counts = missing_counts[missing_counts > 0]

    if missing_counts.empty:
        return None

    chart_data = pd.DataFrame({
        "Column": missing_counts.index,
        "Missing Values": missing_counts.values
    })

    figure = px.bar(
        chart_data,
        x="Column",
        y="Missing Values",
        title="Missing Values by Column",
        labels={
            "Column": "Column Name",
            "Missing Values": "Number of Missing Values"
        },
        color="Missing Values",
        color_continuous_scale="Teal"
    )

    figure.update_layout(
        template="plotly_white",
        xaxis_title="Column Name",
        yaxis_title="Missing Value Count"
    )

    return figure


def create_duplicate_chart(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot visualize an empty dataset.")

    duplicate_count = int(dataframe.duplicated().sum())
    unique_count = len(dataframe) - duplicate_count

    chart_data = pd.DataFrame({
        "Record Type": ["Unique Records", "Duplicate Records"],
        "Count": [unique_count, duplicate_count]
    })

    figure = px.pie(
        chart_data,
        names="Record Type",
        values="Count",
        title="Unique vs Duplicate Records",
        hole=0.45,
        color_discrete_sequence=["#20A486", "#F4A261"]
    )

    figure.update_layout(template="plotly_white")

    return figure


def create_numeric_distribution_chart(dataframe, column):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot visualize an empty dataset.")

    if column not in dataframe.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(dataframe[column]):
        raise ValueError(f"Column '{column}' must contain numeric data.")

    values = dataframe[column].dropna()

    if values.empty:
        raise ValueError(f"Column '{column}' contains no numeric values.")

    figure = px.histogram(
        dataframe,
        x=column,
        title=f"Distribution of {column}",
        labels={column: column},
        color_discrete_sequence=["#3985C9"],
        marginal="box"
    )

    figure.update_layout(
        template="plotly_white",
        xaxis_title=column,
        yaxis_title="Frequency"
    )

    return figure


def create_before_after_chart(original_data, cleaned_data, column):
    if not isinstance(original_data, pd.DataFrame):
        raise TypeError("Original data must be a Pandas DataFrame.")

    if not isinstance(cleaned_data, pd.DataFrame):
        raise TypeError("Cleaned data must be a Pandas DataFrame.")

    if original_data.empty or cleaned_data.empty:
        raise ValueError("Both datasets must contain data.")

    if column not in original_data.columns:
        raise ValueError(f"Column '{column}' does not exist in original data.")

    if column not in cleaned_data.columns:
        raise ValueError(f"Column '{column}' does not exist in cleaned data.")

    comparison_data = pd.DataFrame({
        "Dataset": ["Before Cleaning", "After Cleaning"],
        "Missing Values": [
            int(original_data[column].isnull().sum()),
            int(cleaned_data[column].isnull().sum())
        ]
    })

    figure = px.bar(
        comparison_data,
        x="Dataset",
        y="Missing Values",
        title=f"Missing Values Before and After Cleaning: {column}",
        color="Dataset",
        color_discrete_sequence=["#3985C9", "#20A486"]
    )

    figure.update_layout(
        template="plotly_white",
        xaxis_title="Dataset",
        yaxis_title="Missing Value Count",
        showlegend=False
    )

    return figure
