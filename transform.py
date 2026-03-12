import pandas as pd

def transform_data(df):
    # Step 1: Drop rows with missing values
    df = df.dropna()
    print(f"✅ Removed missing values. Rows remaining: {len(df)}")

    # Step 2: Clean up column names (lowercase, replace spaces with underscores)
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    print("✅ Column names cleaned!")

    # Step 3: Add a happiness tier column
    def assign_tier(score):
        if score >= 6.5:
            return "High"
        elif score >= 5.0:
            return "Medium"
        else:
            return "Low"

    # Find the happiness score column automatically
    score_col = [col for col in df.columns if "score" in col or "happiness" in col][0]
    df["happiness_tier"] = df[score_col].apply(assign_tier)
    print("✅ Happiness tiers assigned!")

    print(df.head())
    return df
from extract import extract_data

raw = extract_data()
transform_data(raw)