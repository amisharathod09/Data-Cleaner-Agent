
import streamlit as st
import pandas as pd

from modules.data_loader import load_dataset
from modules.data_profiler import profile_dataset
from modules.missing_values import handle_missing_values
from modules.duplicate_handler import detect_duplicates, remove_duplicates
from modules.data_type_handler import convert_column_type
from modules.outlier_detector import detect_outliers, handle_outliers
from modules.visualizations import (
    create_missing_values_chart,
    create_duplicate_chart,
    create_numeric_distribution_chart,
    create_before_after_chart
)
from modules.data_exporter import export_to_csv, export_to_excel
from modules.report_generator import generate_cleaning_report, format_cleaning_report
from utils.validators import (
    validate_file_extension,
    validate_file_size,
    validate_dataframe
)
from utils.helpers import (
    calculate_cleaning_statistics,
    get_dataset_summary,
    format_file_size
)

# Page configuration
st.set_page_config(
    page_title="Data Cleaner Agent",
    page_icon="🧹",
    layout="wide"
)

# Initialize application session state
if "original_data" not in st.session_state:
    st.session_state.original_data = None

if "cleaned_data" not in st.session_state:
    st.session_state.cleaned_data = None

if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None

if "cleaning_actions" not in st.session_state:
    st.session_state.cleaning_actions = []
# Application title
st.title("🧹 Data Cleaner Agent")

st.write(
    "Welcome to Data Cleaner Agent! "
    "Upload, analyze, clean, and visualize your datasets."
)

# Sidebar navigation
st.sidebar.title("Navigation")

selected_page = st.sidebar.radio(
    "Go to",
    [
        "Home",
        "Data Upload",
        "Data Profiling",
        "Data Cleaning",
        "Data Visualization",
        "Export & Report"
    ]
)

# Display selected page
if selected_page == "Home":
    st.header("Welcome")
    st.info(
        "Your data cleaning workspace is ready. "
        "Use the sidebar to explore the application."
    )


elif selected_page == "Data Upload":
    st.header("Data Upload")

    st.write(
        "Upload your CSV or Excel dataset to begin analyzing and cleaning your data."
    )

    uploaded_file = st.file_uploader(
        "Choose a dataset",
        type=["csv", "xlsx", "xlsm"],
        help="Supported formats: CSV, XLSX and XLSM. Maximum size: 50 MB."
    )

    if "uploaded_file_signature" not in st.session_state:
        st.session_state.uploaded_file_signature = None

    if uploaded_file is not None:
        try:
            # Identify the uploaded file
            import hashlib

            file_signature = hashlib.sha256(
                uploaded_file.getvalue()
            ).hexdigest()

            # Initialize data only when a new file is uploaded
            if file_signature != st.session_state.uploaded_file_signature:

                validate_file_extension(uploaded_file.name)
                validate_file_size(uploaded_file.size)

                dataframe = load_dataset(uploaded_file)
                validate_dataframe(dataframe)

                st.session_state.original_data = dataframe.copy(deep=True)
                st.session_state.cleaned_data = dataframe.copy(deep=True)
                st.session_state.uploaded_file_name = uploaded_file.name
                st.session_state.cleaning_actions = []
                st.session_state.uploaded_file_signature = file_signature

                st.success("Dataset uploaded successfully!")

            dataframe = st.session_state.original_data

            st.subheader("Dataset Information")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Total Rows", f"{len(dataframe):,}")

            with col2:
                st.metric("Total Columns", f"{len(dataframe.columns):,}")

            with col3:
                st.metric("File Size", format_file_size(uploaded_file.size))

            st.write("**File Name:**", uploaded_file.name)

            st.subheader("Dataset Preview")
            st.dataframe(dataframe.head(10), width="stretch")

            st.subheader("Column Information")
            st.write(
                dataframe.dtypes.astype(str).rename("Data Type").to_frame()
            )

        except Exception as error:
            st.error(f"Unable to upload dataset: {error}")

    elif st.session_state.original_data is not None:
        st.info(
            f"Currently loaded dataset: {st.session_state.uploaded_file_name}"
        )
    else:
        st.info("Please upload a CSV or Excel file to get started.")

elif selected_page == "Data Profiling":
    st.header("Data Profiling")

    if st.session_state.cleaned_data is None:
        st.warning("Please upload a dataset first.")

    else:
        dataframe = st.session_state.cleaned_data

        profile = profile_dataset(dataframe)

        st.subheader("Dataset Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Rows", f"{profile['total_rows']:,}")

        with col2:
            st.metric("Total Columns", f"{profile['total_columns']:,}")

        with col3:
            st.metric(
                "Duplicate Records",
                f"{profile['duplicate_records']:,}"
            )

        st.divider()

        st.subheader("Column Information")

        st.dataframe(
            profile["column_information"],
            width="stretch"
        )

        st.subheader("Numeric Summary")

        if not profile["numeric_summary"].empty:
            st.dataframe(
                profile["numeric_summary"],
                width="stretch"
            )
        else:
            st.info("No numeric columns found.")

        st.subheader("Categorical Summary")

        if profile["categorical_summary"]:
            categorical_dataframe = pd.DataFrame.from_dict(
                profile["categorical_summary"],
                orient="index"
            )

            categorical_dataframe.index.name = "Column Name"

            st.dataframe(
                categorical_dataframe,
                width="stretch"
            )
        else:
            st.info("No categorical columns found.")



elif selected_page == "Data Cleaning":
    st.header("Data Cleaning")

    if st.session_state.original_data is not None:

        if st.button("Reset Cleaned Data"):

            st.session_state.cleaned_data = (
                st.session_state.original_data.copy(deep=True)
            )

            st.session_state.cleaning_actions = []

            st.session_state.pop("generated_report", None)

            st.rerun()


    if st.session_state.cleaned_data is None:
        st.warning("Please upload a dataset first.")

    else:
        dataframe = st.session_state.cleaned_data

        st.subheader("Missing Value Analysis")

        missing_counts = dataframe.isnull().sum()
        total_missing = int(missing_counts.sum())

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Missing Values", f"{total_missing:,}")

        with col2:
            st.metric(
                "Columns with Missing Values",
                int((missing_counts > 0).sum())
            )

        missing_information = pd.DataFrame({
            "Column Name": dataframe.columns,
            "Missing Values": missing_counts.values,
            "Missing Percentage (%)": (
                missing_counts / len(dataframe) * 100
            ).round(2).values
        })

        st.dataframe(
            missing_information,
            width="stretch"
        )

        if total_missing == 0:
            st.success("No missing values found in this dataset.")

        else:
            st.divider()

            st.subheader("Handle Missing Values")

            strategy_options = {
                "Drop Rows": "drop_rows",
                "Drop Columns": "drop_columns",
                "Mean": "mean",
                "Median": "median",
                "Zero": "zero",
                "Mode": "mode",
                "Custom Value": "custom"
            }

            selected_strategy = st.selectbox(
                "Select Cleaning Strategy",
                list(strategy_options.keys())
            )

            selected_columns = st.multiselect(
                "Select Columns",
                dataframe.columns.tolist(),
                default=missing_counts[
                    missing_counts > 0
                ].index.tolist()
            )

            custom_value = None

            if selected_strategy == "Custom Value":
                custom_value = st.text_input(
                    "Enter Custom Fill Value"
                )

            if st.button("Apply Missing Value Cleaning"):

                if not selected_columns:
                    st.warning("Please select at least one column.")

                else:
                    try:
                        result = handle_missing_values(
                            dataframe=dataframe,
                            strategy=strategy_options[selected_strategy],
                            columns=selected_columns,
                            custom_value=custom_value
                        )

                        st.session_state.cleaned_data = (
                            result["cleaned_data"]
                        )

                        st.session_state.cleaning_actions.append({
                            "action": "Missing Value Handling",
                            "strategy": selected_strategy,
                            "columns": selected_columns,
                            "values_filled": result["values_filled"],
                            "rows_removed": result["rows_removed"],
                            "columns_removed": result["columns_removed"]
                        })

                        st.success("Missing value cleaning completed!")

                        st.write(
                            "**Missing Values Before:**",
                            result["missing_before"]
                        )

                        st.write(
                            "**Missing Values After:**",
                            result["missing_after"]
                        )

                        st.write(
                            "**Values Filled:**",
                            result["values_filled"]
                        )

                        st.write(
                            "**Rows Removed:**",
                            result["rows_removed"]
                        )

                        st.write(
                            "**Columns Removed:**",
                            result["columns_removed"]
                        )

                        st.subheader("Cleaned Dataset Preview")

                        st.dataframe(
                            result["cleaned_data"].head(10),
                            width="stretch"
                        )

                    except Exception as error:
                        st.error(f"Cleaning failed: {error}")

        st.divider()

        # Duplicate Record Analysis
        st.subheader("Duplicate Record Analysis")

        duplicate_result = detect_duplicates(dataframe)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Duplicate Records",
                duplicate_result["duplicate_count"]
            )

        with col2:
            st.metric(
                "Unique Records",
                len(dataframe) - duplicate_result["duplicate_count"]
            )

        if duplicate_result["has_duplicates"]:

            st.warning("Duplicate records detected!")

            st.subheader("Duplicate Records Preview")

            st.dataframe(
                duplicate_result["duplicate_preview"],
                width="stretch"
            )

            confirm_removal = st.checkbox(
                "I confirm that I want to remove duplicate records.",
                key="confirm_duplicate_removal"
            )

            if st.button("Remove Duplicate Records"):

                if not confirm_removal:
                    st.warning("Please confirm before removing duplicates.")

                else:
                    try:
                        result = remove_duplicates(dataframe)

                        st.session_state.cleaned_data = (
                            result["cleaned_data"]
                        )

                        st.session_state.cleaning_actions.append({
                            "action": "Duplicate Removal",
                            "duplicates_removed": result["duplicates_removed"]
                        })

                        st.success("Duplicate records removed successfully!")

                        st.write(
                            "**Original Rows:**",
                            result["original_rows"]
                        )

                        st.write(
                            "**Final Rows:**",
                            result["final_rows"]
                        )

                        st.write(
                            "**Duplicates Removed:**",
                            result["duplicates_removed"]
                        )

                        st.subheader("Cleaned Dataset Preview")

                        st.dataframe(
                            result["cleaned_data"].head(10),
                            width="stretch"
                        )

                    except Exception as error:
                        st.error(f"Duplicate removal failed: {error}")

        else:
            st.success("No duplicate records found in this dataset.")

        st.divider()
        
        # Outlier Detection and Handling
        st.subheader("Outlier Detection & Handling")

        numeric_columns = dataframe.select_dtypes(
            include="number"
        ).columns.tolist()

        if not numeric_columns:
            st.info("No numeric columns available for outlier detection.")

        else:
            selected_outlier_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="outlier_column"
            )

            multiplier = st.number_input(
                "IQR Multiplier",
                min_value=0.1,
                value=1.5,
                step=0.1,
                key="outlier_multiplier"
            )

            try:
                outlier_result = detect_outliers(
                    dataframe=dataframe,
                    column=selected_outlier_column,
                    multiplier=multiplier
                )

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Outliers Detected",
                        outlier_result["outlier_count"]
                    )

                with col2:
                    st.metric(
                        "Outlier Percentage",
                        f"{outlier_result['outlier_percentage']}%"
                    )

                with col3:
                    st.metric(
                        "IQR",
                        round(float(outlier_result["iqr"]), 2)
                    )

                st.write(
                    "**Lower Boundary:**",
                    round(float(outlier_result["lower_bound"]), 2)
                )

                st.write(
                    "**Upper Boundary:**",
                    round(float(outlier_result["upper_bound"]), 2)
                )

                if outlier_result["outlier_count"] > 0:

                    st.warning("Outliers detected in this column.")

                    st.subheader("Outlier Records Preview")

                    st.dataframe(
                        outlier_result["outlier_preview"],
                        width="stretch"
                    )

                    st.divider()

                    st.subheader("Handle Detected Outliers")

                    outlier_method = st.selectbox(
                        "Select Handling Method",
                        ["Remove Outliers", "Cap Outliers"],
                        key="outlier_method"
                    )

                    confirm_outlier_handling = st.checkbox(
                        "I confirm that I want to apply this outlier handling method.",
                        key="confirm_outlier_handling"
                    )

                    if st.button("Apply Outlier Handling"):

                        if not confirm_outlier_handling:
                            st.warning(
                                "Please confirm before handling outliers."
                            )

                        else:
                            try:
                                method = (
                                    "remove"
                                    if outlier_method == "Remove Outliers"
                                    else "cap"
                                )

                                result = handle_outliers(
                                    dataframe=dataframe,
                                    column=selected_outlier_column,
                                    method=method,
                                    multiplier=multiplier
                                )

                                st.session_state.cleaned_data = (
                                    result["cleaned_data"]
                                )

                                st.session_state.cleaning_actions.append({
                                    "action": "Outlier Handling",
                                    "column": selected_outlier_column,
                                    "method": outlier_method,
                                    "outliers_detected": result["outliers_detected"],
                                    "rows_removed": result["rows_removed"]
                                })

                                st.success(
                                    "Outlier handling completed successfully!"
                                )

                                st.write(
                                    "**Outliers Detected:**",
                                    result["outliers_detected"]
                                )

                                st.write(
                                    "**Rows Removed:**",
                                    result["rows_removed"]
                                )

                                st.write(
                                    "**Original Rows:**",
                                    len(dataframe)
                                )

                                st.write(
                                    "**Final Rows:**",
                                    len(result["cleaned_data"])
                                )

                                st.subheader("Cleaned Dataset Preview")

                                st.dataframe(
                                    result["cleaned_data"].head(10),
                                    width="stretch"
                                )

                            except Exception as error:
                                st.error(
                                    f"Outlier handling failed: {error}"
                                )

                else:
                    st.success("No outliers found in this column.")

            except Exception as error:
                st.error(f"Outlier detection failed: {error}")

        # Data Type Conversion
        st.subheader("Data Type Conversion")

        selected_column = st.selectbox(
            "Select Column",
            dataframe.columns.tolist(),
            key="type_conversion_column"
        )

        type_options = {
            "Integer": "integer",
            "Float": "float",
            "String": "string",
            "Date": "date",
            "Datetime": "datetime"
        }

        selected_type = st.selectbox(
            "Select Target Data Type",
            list(type_options.keys()),
            key="type_conversion_target"
        )

        if selected_type in ["Date", "Datetime"]:
            date_format = st.text_input(
                "Date Format (optional, e.g. %Y-%m-%d)",
                key="type_conversion_date_format"
            )
        else:
            date_format = None

        if st.button("Convert Data Type"):

            try:
                result = convert_column_type(
                    dataframe=dataframe,
                    column=selected_column,
                    target_type=type_options[selected_type],
                    date_format=date_format if date_format else None
                )

                st.session_state.cleaned_data = (
                    result["cleaned_data"]
                )

                st.session_state.cleaning_actions.append({
                    "action": "Data Type Conversion",
                    "column": result["column"],
                    "target_type": result["target_type"],
                    "failed_conversions": result["failed_conversions"],
                    "successful_conversions": result["successful_conversions"]
                })

                st.success("Data type conversion completed!")

                st.write(
                    "**Original Data Type:**",
                    result["original_dtype"]
                )

                st.write(
                    "**New Data Type:**",
                    result["new_dtype"]
                )

                st.write(
                    "**Successful Conversions:**",
                    result["successful_conversions"]
                )

                st.write(
                    "**Failed Conversions:**",
                    result["failed_conversions"]
                )

                st.subheader("Converted Dataset Preview")

                st.dataframe(
                    result["cleaned_data"].head(10),
                    width="stretch"
                )

            except Exception as error:
                st.error(f"Data type conversion failed: {error}")



elif selected_page == "Data Visualization":
    st.header("Data Visualization")

    if st.session_state.original_data is None:
        st.warning("Please upload a dataset first.")

    else:
        original_data = st.session_state.original_data
        cleaned_data = st.session_state.cleaned_data

        st.subheader("Dataset Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Original Rows", len(original_data))

        with col2:
            st.metric("Cleaned Rows", len(cleaned_data))

        with col3:
            st.metric(
                "Rows Removed",
                len(original_data) - len(cleaned_data)
            )

        st.divider()

        # Missing Values Visualization
        st.subheader("Missing Values Analysis")

        missing_chart = create_missing_values_chart(cleaned_data)

        if missing_chart is not None:
            st.plotly_chart(missing_chart, width="stretch")
        else:
            st.success("No missing values found.")

        # Duplicate Records Visualization
        st.divider()
        st.subheader("Duplicate Records Analysis")

        duplicate_chart = create_duplicate_chart(cleaned_data)

        st.plotly_chart(duplicate_chart, width="stretch")

        # Numeric Distribution Visualization
        st.divider()
        st.subheader("Numeric Column Distribution")

        numeric_columns = cleaned_data.select_dtypes(
            include="number"
        ).columns.tolist()

        if numeric_columns:
            selected_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="visualization_numeric_column"
            )

            try:
                distribution_chart = create_numeric_distribution_chart(
                    cleaned_data,
                    selected_column
                )

                st.plotly_chart(
                    distribution_chart,
                    width="stretch"
                )

            except Exception as error:
                st.error(f"Chart creation failed: {error}")

        else:
            st.info("No numeric columns available for visualization.")

        # Before and After Cleaning Comparison
        st.divider()
        st.subheader("Before and After Cleaning Comparison")

        common_columns = [
            column
            for column in original_data.columns
            if column in cleaned_data.columns
        ]

        if common_columns:
            comparison_column = st.selectbox(
                "Select Column for Comparison",
                common_columns,
                key="comparison_column"
            )

            comparison_chart = create_before_after_chart(
                original_data,
                cleaned_data,
                comparison_column
            )

            st.plotly_chart(
                comparison_chart,
                width="stretch"
            )

        else:
            st.info("No common columns available for comparison.")



elif selected_page == "Export & Report":
    st.header("Export & Report")

    if st.session_state.original_data is None:
        st.warning("Please upload a dataset first.")

    else:
        original_data = st.session_state.original_data
        cleaned_data = st.session_state.cleaned_data

        st.subheader("Export Cleaned Dataset")

        st.write(
            "Download your cleaned dataset in your preferred format."
        )

        col1, col2 = st.columns(2)

        with col1:
            try:
                csv_data = export_to_csv(cleaned_data)

                st.download_button(
                    label="Download CSV",
                    data=csv_data,
                    file_name="cleaned_dataset.csv",
                    mime="text/csv"
                )

            except Exception as error:
                st.error(f"CSV export failed: {error}")

        with col2:
            try:
                excel_data = export_to_excel(cleaned_data)

                st.download_button(
                    label="Download Excel",
                    data=excel_data,
                    file_name="cleaned_dataset.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            except Exception as error:
                st.error(f"Excel export failed: {error}")

        st.divider()

        st.subheader("Cleaning Report")

        if st.button("Generate Cleaning Report"):

            try:
                report = generate_cleaning_report(
                    original_data=original_data,
                    cleaned_data=cleaned_data,
                    cleaning_actions=st.session_state.cleaning_actions
                )

                formatted_report = format_cleaning_report(report)

                st.session_state.generated_report = formatted_report

                st.success("Cleaning report generated successfully!")

            except Exception as error:
                st.error(f"Report generation failed: {error}")

        if st.session_state.get("generated_report"):

            st.subheader("Cleaning Report Preview")

            st.text(st.session_state.generated_report)

            st.download_button(
                label="Download Cleaning Report",
                data=st.session_state.generated_report,
                file_name="data_cleaning_report.txt",
                mime="text/plain"
            )

