import pandas as pd

def extract_data():
    df = pd.read_csv("happiness.csv")
    print("✅ Data loaded successfully!")
    print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
    print(df.head())
    return df

extract_data()
