

import pandas as pd
from sqlalchemy import text
from src.extract import extract_data
from src.transform import transform_data
from src.config import engine

def load_data(df: pd.DataFrame, table_name: str):
    """
    Load DataFrame into PostgreSQL
    """
    try:
        df.to_sql(table_name, engine, if_exists="replace", index=False)
        print(f"✅ Data loaded successfully into table: {table_name}")
    except Exception as e:
        print("❌ Error loading data:", e)

if __name__ == "__main__":
    file_path = "data/USvideos.csv"

    # Extract
    df = extract_data(file_path)

    # Transform
    df_clean = transform_data(df)

    # Load into Postgres
    load_data(df_clean, "youtube_videos")

    # Verify row count
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM youtube_videos"))
        count = result.scalar()
        print(f"📊 Total rows in youtube_videos: {count}")
