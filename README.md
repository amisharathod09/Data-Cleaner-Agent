# Data Cleaner Agent

**Data Cleaner Agent** is a Python-based data cleaning and analytics application built with Streamlit. It helps users identify data quality issues, clean datasets using configurable strategies, visualize improvements, and export cleaned datasets with detailed cleaning reports.

**Live Demo:** https://amisha-data-cleaner.streamlit.app/

**GitHub Repository:** https://github.com/amisharathod09/Data-Cleaner-Agent

## Features

- **Data Upload:** Upload CSV and Excel files with file validation.
- **Data Profiling:** Explore dataset structure, column data types, missing values, duplicates, and statistical summaries.
- **Missing Value Handling:** Handle missing values using mean, median, mode, zero, custom values, or row and column removal.
- **Duplicate Handling:** Identify duplicate records and remove them when required.
- **Data Type Conversion:** Convert columns into integer, float, string, date, and datetime formats.
- **Outlier Detection:** Detect outliers using the Interquartile Range (IQR) method and remove or cap them.
- **Data Visualization:** Explore data quality through interactive charts.
- **Before-and-After Comparison:** Compare original and cleaned datasets.
- **Data Export:** Download cleaned datasets in CSV and Excel formats.
- **Cleaning Reports:** Generate and download reports summarizing cleaning activities.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Streamlit | Web application interface |
| Plotly | Interactive visualizations |
| OpenPyXL | Excel file processing |
| Pytest | Automated testing |

## Project Structure

```text
Data-Cleaner-Agent/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── modules/
│   ├── data_loader.py
│   ├── data_profiler.py
│   ├── missing_values.py
│   ├── duplicate_handler.py
│   ├── data_type_handler.py
│   ├── outlier_detector.py
│   ├── visualizations.py
│   ├── data_exporter.py
│   └── report_generator.py
├── utils/
├── tests/
├── sample_data/
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/amisharathod09/Data-Cleaner-Agent.git
```

### 2. Navigate to the Project Directory

```bash
cd Data-Cleaner-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## Testing

Run the automated test suite using:

```bash
python -m pytest -v
```

**Latest test result:** 56 tests passed.

## Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:** https://amisha-data-cleaner.streamlit.app/

## Project Status

Completed and deployed.

## Author

**Amisha Rathod**

GitHub: https://github.com/amisharathod09