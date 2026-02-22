from sqlalchemy import create_engine

def upload_to_warehouse(df):
    USER = 'root'
    PASSWORD = 'Grandfanatic2024!'
    HOST = '127.0.0.1'
    DATABASE = 'executive_insight'

    engine = create_engine(f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}/{DATABASE}")
    
    df.to_sql('fact_sales', con= engine, if_exists='replace', index=False)
    print("Data successfully loaded into the SQL Warehouse!")