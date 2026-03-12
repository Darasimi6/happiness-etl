import sqlite3
import pandas as pd
from extract import extract_data
from transform import transform_data

def load_data(df):
    # Connect to (or create) a database file
    conn = sqlite3.connect("happiness.db")

    # Save the clean data into a table called "happiness"
    df.to_sql("happiness", conn, if_exists="replace", index=False)

    print("✅ Data loaded into database successfully!")
    print(f"✅ {len(df)} rows saved to happiness.db")

    # Confirm it worked by reading it back
    result = pd.read_sql("SELECT * FROM happiness LIMIT 5", conn)
    print(result)

    conn.close()

# Run the full pipeline
raw = extract_data()
clean = transform_data(raw)
load_data(clean)
print("🎉 ETL Pipeline Complete!")
