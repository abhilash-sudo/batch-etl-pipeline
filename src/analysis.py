import duckdb

def analyze_data():
    conn = duckdb.connect()
    
    # We can query the Parquet file directly!
    parquet_file = "data/processed/transactions.parquet"
    
    print("--- Total Sales by Category ---")
    query = f"""
        SELECT 
            category,
            SUM(amount) as total_sales,
            COUNT(*) as transaction_count,
            AVG(amount) as avg_transaction_value
        FROM '{parquet_file}'
        GROUP BY category
        ORDER BY total_sales DESC
    """
    result = conn.execute(query).df()
    print(result)
    
    print("\n--- Daily Sales Trend (Last 7 Days) ---")
    # Using window functions or simple aggregations
    query_trend = f"""
        SELECT 
            transaction_date,
            SUM(amount) as daily_revenue
        FROM '{parquet_file}'
        WHERE transaction_date >= (SELECT MAX(transaction_date) - INTERVAL 7 DAY FROM '{parquet_file}')
        GROUP BY transaction_date
        ORDER BY transaction_date
    """
    result_trend = conn.execute(query_trend).df()
    print(result_trend)

if __name__ == "__main__":
    analyze_data()
