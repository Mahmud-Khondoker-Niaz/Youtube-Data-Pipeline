import pandas as pd
from src.extract import extract_data

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and transform YouTube dataset
    """
    print("🔄 Starting data transformation...")

    # Drop duplicates
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]
    print(f"Removed {before - after} duplicate rows")

    # Handle missing values (drop rows with NaN)
    df = df.dropna()
    print(f"After dropping NA values: {df.shape}")

    # Convert trending_date to datetime if exists
    if "trending_date" in df.columns:
        try:
            df["trending_date"] = pd.to_datetime(df["trending_date"], errors="coerce")
            print("Converted trending_date to datetime")
        except Exception as e:
            print("⚠️ Could not convert trending_date:", e)

    # Ensure likes, views, comment_count are numeric (if exist)
    for col in ["views", "likes", "dislikes", "comment_count"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)
            print(f"Converted {col} to numeric")

    print("✅ Transformation complete! Final shape:", df.shape)
    return df

if __name__ == "__main__":
    file_path = "data/USvideos.csv"
    df = extract_data(file_path)
    df_clean = transform_data(df)
    print(df_clean.head())
