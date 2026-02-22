import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_mock_data():
    north_data = {
        'transaction_id': range(1001, 1021),
        'date': [(datetime.now() - timedelta(days=x)).strftime('%Y-%m-%d') for x in range(20)],
        'product': np.random.choice(['Laptop', 'Monitor', 'Keyboard', 'Mouse'], 20),
        'units_sold': np.random.randint(1, 10, 20),
        'unit_price_cad': [2500, 300, 100, 50] * 5,
        'warehouse': 'North_MTL'
    }
    
    south_data = {
        'transaction_id': range(2001, 2021),
        'date': [(datetime.now() - timedelta(days=x)).strftime('%d/%m/%Y') for x in range(20)],
        'product': np.random.choice(['Laptop', 'Monitor', 'Keyboard', 'Mouse'], 20),
        'units_sold': [np.nan if i % 7 == 0 else np.random.randint(1, 10) for i in range(20)],
        'unit_price_usd': [2200, 280, 85, 45] * 5,
        'warehouse': 'South_NY'
    }

    pd.DataFrame(north_data).to_csv('data/raw/warehouse_north.csv', index=False)
    pd.DataFrame(south_data).to_csv('data/raw/warehouse_south.csv', index=False)
    print("Messy warehouse data generated in data/ folder!")

if __name__ == "__main__":
    generate_mock_data()
