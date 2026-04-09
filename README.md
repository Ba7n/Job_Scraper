# Pharma Sales Analysis

A data analysis project for pharmaceutical sales data exploration, cleaning, and visualization.

## Project Overview

This project analyzes pharmaceutical sales data across different time granularities (hourly, daily, weekly, and monthly) to identify trends, patterns, and insights for business decision-making.

## Project Structure

```
pharma-sales-analysis/
├── data/
│   ├── raw/                          # Original, unprocessed data files
│   │   ├── saleshourly.csv
│   │   ├── salesdaily.csv
│   │   ├── salesweekly.csv
│   │   └── salesmonthly.csv
│   └── processed/                    # Cleaned and processed data
│       └── cleaned_sales.csv
├── notebooks/                         # Jupyter notebooks for analysis
│   └── 01_data_cleaning.ipynb
├── src/                              # Python source code
│   └── data_processing.py
├── powerbi/                          # Power BI reports and dashboards
├── outputs/                          # Generated outputs
│   ├── charts/                       # Visualization outputs
│   └── tables/                       # Data tables and summaries
├── reports/                          # Analysis reports
│   └── insights_summary.md
└── README.md                         # This file
```

## Data Files

### Raw Data (`data/raw/`)
- **saleshourly.csv**: Hourly sales data
- **salesdaily.csv**: Daily sales data
- **salesweekly.csv**: Weekly sales data
- **salesmonthly.csv**: Monthly sales data

### Processed Data (`data/processed/`)
- **cleaned_sales.csv**: Cleaned and consolidated sales data ready for analysis

## Getting Started

### Prerequisites
- Python 3.7+
- Jupyter Notebook
- Required packages: pandas, numpy, matplotlib, seaborn

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd pharma-sales-analysis
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

1. **Data Cleaning**: Start with the data cleaning notebook
```bash
jupyter notebook notebooks/01_data_cleaning.ipynb
```

2. **Data Processing**: Use the Python module for processing
```python
from src.data_processing import process_sales_data
processed_data = process_sales_data('data/raw/')
```

3. **Visualization**: Check the outputs folder for charts and insights

## Key Features

- Multi-granularity sales data analysis (hourly, daily, weekly, monthly)
- Data cleaning and validation pipeline
- Automated reporting with insights summary
- Power BI integration for interactive dashboards
- Comprehensive data visualizations

## Outputs

- **Charts**: Visualizations saved in `outputs/charts/`
- **Tables**: Summary tables and statistics in `outputs/tables/`
- **Reports**: Key insights and findings in `reports/`

## Contributing

1. Create a new branch for your feature
2. Make your changes and test thoroughly
3. Create a pull request with a clear description

## Notes

- Raw CSV files are not committed to version control (configured in `.gitignore`)
- Processed data in `data/processed/` is tracked for reproducibility
- Ensure all notebooks are run in order for proper data dependencies

## Contact

For questions or issues, please create an issue in the repository.
