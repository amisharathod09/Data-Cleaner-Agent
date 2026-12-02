
import pandas as pd
from io import BytesIO


def load_dataset(uploaded_file):
    """
    Load a CSV or Excel file into a Pandas DataFrame.

    Supports common CSV encodings:
    UTF-8, UTF-8 with BOM, CP1252 and Latin-1.

    Returns:
        DataFrame containing the uploaded dataset.
    """

    if uploaded_file is None:
        raise ValueError("Please upload a file.")

    file_name = uploaded_file.name.lower()

    try:
        file_content = uploaded_file.getvalue()

        if not file_content:
            raise ValueError("The uploaded file is empty.")

        if file_name.endswith(".csv"):

            encodings = ["utf-8-sig", "utf-8", "cp1252", "latin1"]

            dataframe = None

            for encoding in encodings:
                try:
                    dataframe = pd.read_csv(
                        BytesIO(file_content),
                        encoding=encoding
                    )
                    break

                except UnicodeDecodeError:
                    continue

            if dataframe is None:
                raise ValueError(
                    "Unable to decode CSV file. Please check its encoding."
                )

        elif file_name.endswith((".xlsx", ".xlsm")):

            dataframe = pd.read_excel(
                BytesIO(file_content),
                engine="openpyxl"
            )

        else:
            raise ValueError(
                "Unsupported file format. Please upload a CSV or Excel (.xlsx, .xlsm) file."
            )

        if dataframe.empty:
            raise ValueError("The uploaded file contains no data.")

        return dataframe.copy(deep=True)

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Unable to read the uploaded file: {error}"
        ) from error
