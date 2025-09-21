import pandas as pd
import os

def extract_data(file_path: str):
    """
    Extract dataset from csv file
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError (f" File not found: {file_path}") # some Kaggle files need latin1
    df = pd.read_csv(file_path, encoding = "latin1")
    print(f"Data extracted successfully ! Shape:{df.shape}")
    return df
if __name__=="__main__":
    file_path ="data/USvideos.csv" 
    df = extract_data(file_path)
    print(df.head())