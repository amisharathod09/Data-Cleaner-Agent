
# Data Cleaner Agent

A Python-based data cleaning and analytics application built with Streamlit. It helps users identify data quality issues, clean datasets through configurable options, visualize improvements, and export cleaned data with a detailed cleaning report.

## Features

- Upload CSV and Excel files
- Preview datasets and inspect data profiles
- Identify missing values and duplicate records
- Handle missing values using configurable strategies
- Convert column data types
- Detect outliers using the IQR method
- Visualize data quality with interactive charts
- Compare datasets before and after cleaning
- Download cleaned datasets and cleaning reports

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- OpenPyXL

## Project Structure

```text
Data-Cleaner-Agent/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── modules/
├── utils/
├── tests/
└── sample_data/
```

## Installation and Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies:

   `python -m pip install -r requirements.txt`

4. Run the application:

   `streamlit run app.py`

## Project Status

Currently under development.

## Author

Amisha Rathod
