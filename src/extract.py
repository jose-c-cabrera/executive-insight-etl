import pandas as pd 
import os

def get_raw_data():
    north_path = 'data/raw/warehouse_north.csv'
    south_path = 'data/raw/warehouse_south.csv'

    df_n = pd.read_csv(north_path)
    df_s = pd.read_csv(south_path)

    print(f"Extraction complete: Found {len(df_n) + len(df_s)} total raw records.")
    return df_n, df_s