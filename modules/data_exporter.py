
import pandas as pd
from io import BytesIO


def export_to_csv(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot export an empty dataset.")

    try:
        output = BytesIO()
        dataframe.to_csv(output, index=False, encoding="utf-8")
        output.seek(0)
        return output.getvalue()

    except Exception as error:
        raise ValueError(f"Unable to export CSV file: {error}") from error


def export_to_excel(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if dataframe.empty:
        raise ValueError("Cannot export an empty dataset.")

    try:
        output = BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            dataframe.to_excel(
                writer,
                index=False,
                sheet_name="Cleaned Data"
            )

        output.seek(0)
        return output.getvalue()

    except Exception as error:
        raise ValueError(f"Unable to export Excel file: {error}") from error
