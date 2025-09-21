from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

if __name__ == "__main__":
    file_path = "data/USvideos.csv"
    df = extract_data(file_path)
    df_clean = transform_data(df)
    load_data(df_clean, "youtube_videos")
    print("🚀 ETL pipeline completed!")
