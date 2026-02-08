# Batch ETL Pipeline

A simple Batch ETL (Extract, Transform, Load) pipeline that generates mock transaction data, transforms it (cleaning and validation), converts it to Parquet format, and performs SQL analysis using DuckDB.

## Project Structure

- `src/generate_data.py`: Generates dummy transaction data in CSV format.
- `src/etl.py`: Reads the CSV, cleans the data, and saves it as a Parquet file.
- `src/analysis.py`: Runs SQL queries on the Parquet file to derive insights.
- `main.py`: Orchestrates the entire pipeline.
- `data/`: Contains raw and processed data (excluded from version control).

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the entire pipeline:

```bash
python main.py
```

Or run individual steps:

```bash
# 1. Generate Data
python src/generate_data.py

# 2. Run ETL
python src/etl.py

# 3. Analyze
python src/analysis.py
```

## Requirements

- Python 3.x
- pandas
- duckdb
- pyarrow
- faker
