import pandas as pd
import os

def clean_and_transform():
    df_north = pd.read_csv('data/raw/warehouse_north.csv')
    df_south = pd.read_csv('data/raw/warehouse_south.csv')

    df_north['date'] = pd.to_datetime(df_north['date'])
    df_south['date'] = pd.to_datetime(df_south['date'], dayfirst=True)

    df_south['units_sold'] = df_south['units_sold'].fillna(0)

    usd_to_cad = 1.35
    df_south['unit_price_cad'] = df_south['unit_price_usd'] * usd_to_cad
    df_south = df_south.drop(columns=['unit_price_usd'])

    df_north.to_csv('data/processed/cleansed_north.csv', index=False)
    df_south.to_csv('data/processed/cleansed_south.csv', index=False)

    df_combined = pd.concat([df_north, df_south], ignore_index=True)
    df_combined['total_revenue_cad'] = df_combined['units_sold'] * df_combined['unit_price_cad']
    
    df_combined.to_csv('data/processed/executive_report.csv', index=False)

    print("✨ Transformation Complete! Files saved in data/processed/")
    return df_combined

if __name__ == "__main__":
    clean_data = clean_and_transform()