from src.data_generator import generate_mock_data
from src.extract import get_raw_data
from src.transform import clean_and_transform
from src.load import upload_to_warehouse

def run_pipeline():
    print("--- Starting ETL Pipeline ---")
    
    generate_mock_data()
    
    get_raw_data() 
    
    cleaned_df = clean_and_transform()
    
    upload_to_warehouse(cleaned_df)
    
    print("--- Pipeline Finished Successfully ---")

if __name__ == "__main__":
    run_pipeline()