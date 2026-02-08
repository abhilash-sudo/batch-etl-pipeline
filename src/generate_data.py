# This file will contain the logic to generate dummy data
import faker
import pandas as pd
import random
from datetime import datetime

def generate_data(num_records=1000):
    print(f"Generating {num_records} records...")
    faker.Faker.seed(42)
    fake = faker.Faker()
    
    data = []
    for _ in range(num_records):
        data.append({
            "transaction_id": fake.uuid4(),
            "customer_name": fake.name(),
            "transaction_date": fake.date_between(start_date='-1y', end_date='today'),
            "amount": round(random.uniform(10.0, 1000.0), 2),
            "category": random.choice(['Electronics', 'Books', 'Clothing', 'Home', 'Toys']),
            "payment_method": random.choice(['Credit Card', 'PayPal', 'Debit Card', 'Cash']),
            "city": fake.city(),
            "state": fake.state()
        })
        
    df = pd.DataFrame(data)
    
    # Introduce some "dirty" data for the transform step to clean later
    # 1. Missing values
    df.loc[random.sample(range(num_records), 50), 'customer_name'] = None
    df.loc[random.sample(range(num_records), 20), 'amount'] = None
    
    # 2. Invalid types (negative amounts)
    df.loc[random.sample(range(num_records), 10), 'amount'] = -100.0
    
    output_path = "data/raw/transactions.csv"
    from pathlib import Path
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")

if __name__ == "__main__":
    generate_data()
