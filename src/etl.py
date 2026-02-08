import pandas as pd
import duckdb
from pathlib import Path

# Paths
INPUT_PATH = "data/raw/transactions.csv"
OUTPUT_PATH = "data/processed/transactions.parquet"

def extract_data(file_path):
    """
    Reads data from CSV.
    In a real scenario, this could be reading from an API, Database, or S3.
    """
    print(f"Extracting data from {file_path}...")
    try:
        df = pd.read_csv(file_path)
        print(f"Successfully extracted {len(df)} records.")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None

def transform_data(df):
    """
    Cleans and transforms the data.
    """
    print("Transforming data...")
    if df is None:
        return None
    
    # 1. Handling Missing Values
    # Fill missing customer names with "Unknown"
    df['customer_name'] = df['customer_name'].fillna("Unknown")
    
    # Drop rows with missing amounts (critical data)
    initial_count = len(df)
    df = df.dropna(subset=['amount'])
    print(f"Dropped {initial_count - len(df)} rows with missing amounts.")
    
    # 2. Correcting Types & Validating Logic
    # Filter out negative amounts
    initial_count = len(df)
    df = df[df['amount'] >= 0]
    print(f"Dropped {initial_count - len(df)} rows with negative amounts.")
    
    # Ensure transaction_date is datetime
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    
    print("Transformation complete.")
    return df

def load_data(df, output_path):
    """
    Saves the data to Parquet format.
    """
    print(f"Loading data to {output_path}...")
    if df is None:
        return
        
    # Create parent directory if it doesn't exist
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    
    df.to_parquet(output_path, index=False)
    print("Data loaded successfully.")

def run_pipeline():
    # ETL Flow
    raw_data = extract_data(INPUT_PATH)
    clean_data = transform_data(raw_data)
    load_data(clean_data, OUTPUT_PATH)
    
    return clean_data

if __name__ == "__main__":
    run_pipeline()
