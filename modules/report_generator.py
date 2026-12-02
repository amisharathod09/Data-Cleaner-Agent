
import pandas as pd
from datetime import datetime


def generate_cleaning_report(
    original_data,
    cleaned_data,
    cleaning_actions=None
):
    if not isinstance(original_data, pd.DataFrame):
        raise TypeError("Original data must be a Pandas DataFrame.")

    if not isinstance(cleaned_data, pd.DataFrame):
        raise TypeError("Cleaned data must be a Pandas DataFrame.")

    if original_data.empty:
        raise ValueError("Original dataset cannot be empty.")

    if cleaning_actions is None:
        cleaning_actions = []

    if not isinstance(cleaning_actions, list):
        raise TypeError("Cleaning actions must be provided as a list.")

    original_missing = int(original_data.isnull().sum().sum())
    cleaned_missing = int(cleaned_data.isnull().sum().sum())

    original_duplicates = int(original_data.duplicated().sum())
    cleaned_duplicates = int(cleaned_data.duplicated().sum())

    report = {
        "report_title": "Data Cleaning Report",
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "original_dataset": {
            "total_rows": len(original_data),
            "total_columns": len(original_data.columns),
            "missing_values": original_missing,
            "duplicate_records": original_duplicates,
            "column_names": original_data.columns.tolist()
        },

        "cleaning_actions": cleaning_actions,

        "cleaning_summary": {
            "rows_removed": len(original_data) - len(cleaned_data),
            "columns_removed": len(original_data.columns) - len(cleaned_data.columns),
            "missing_values_before": original_missing,
            "missing_values_after": cleaned_missing,
            "missing_values_reduced": original_missing - cleaned_missing,
            "duplicates_before": original_duplicates,
            "duplicates_after": cleaned_duplicates,
            "duplicates_removed": original_duplicates - cleaned_duplicates
        },

        "final_dataset": {
            "total_rows": len(cleaned_data),
            "total_columns": len(cleaned_data.columns),
            "missing_values": cleaned_missing,
            "duplicate_records": cleaned_duplicates,
            "column_names": cleaned_data.columns.tolist()
        }
    }

    return report



def format_cleaning_report(report):
    if not isinstance(report, dict):
        raise TypeError("Report must be provided as a dictionary.")

    if "original_dataset" not in report:
        raise ValueError("Report is missing original dataset information.")

    if "final_dataset" not in report:
        raise ValueError("Report is missing final dataset information.")

    original = report["original_dataset"]
    final = report["final_dataset"]
    summary = report["cleaning_summary"]

    lines = [
        report["report_title"],
        "=" * 50,
        f"Generated At: {report['generated_at']}",
        "",
        "ORIGINAL DATASET",
        "-" * 50,
        f"Total Rows: {original['total_rows']}",
        f"Total Columns: {original['total_columns']}",
        f"Missing Values: {original['missing_values']}",
        f"Duplicate Records: {original['duplicate_records']}",
        "",
        "CLEANING ACTIONS",
        "-" * 50
    ]

    if report["cleaning_actions"]:
        for index, action in enumerate(report["cleaning_actions"], start=1):

            if isinstance(action, dict):
                lines.append(
                    f"{index}. {action.get('action', 'Cleaning Action')}"
                )

                for key, value in action.items():
                    if key != "action":
                        formatted_key = key.replace("_", " ").title()
                        lines.append(f"   {formatted_key}: {value}")

            else:
                lines.append(f"{index}. {action}")

            lines.append("")

    else:
        lines.append("No cleaning actions recorded.")

    lines.extend([
        "",
        "CLEANING SUMMARY",
        "-" * 50,
        f"Rows Removed: {summary['rows_removed']}",
        f"Columns Removed: {summary['columns_removed']}",
        f"Missing Values Before: {summary['missing_values_before']}",
        f"Missing Values After: {summary['missing_values_after']}",
        f"Missing Values Reduced: {summary['missing_values_reduced']}",
        f"Duplicates Before: {summary['duplicates_before']}",
        f"Duplicates After: {summary['duplicates_after']}",
        f"Duplicates Removed: {summary['duplicates_removed']}",
        "",
        "FINAL DATASET",
        "-" * 50,
        f"Total Rows: {final['total_rows']}",
        f"Total Columns: {final['total_columns']}",
        f"Missing Values: {final['missing_values']}",
        f"Duplicate Records: {final['duplicate_records']}",
        "",
        "=" * 50,
        "End of Report"
    ])

    return "\n".join(lines)
