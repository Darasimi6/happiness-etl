# 🌍 World Happiness ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that processes 
World Happiness Report data and loads it into a structured SQL database 
for analysis.

## 📌 What This Project Does
raw CSV data → Python cleaning → SQLite Database

- **Extract:** Reads raw World Happiness Report data from a CSV file
- **Transform:** Cleans missing values, standardizes column names, 
  and assigns happiness tiers (High / Medium / Low) to each country
- **Load:** Saves the clean data into a SQLite database for querying

## 🛠️ Tools & Technologies
- Python (Pandas, SQLite3, SQLAlchemy)
- SQL (SQLite)
- VS Code

## 📁 Project Structure
- `extract.py` — Reads the raw CSV file
- `transform.py` — Cleans and transforms the data
- `load.py` — Loads clean data into SQLite database
- `analysis.sql` — SQL queries for data analysis
- `happiness.db` — Output database (generated on run)

## 🚀 How to Run
1. Install dependencies: `pip install pandas sqlalchemy`
2. Add `happiness.csv` to the project folder
3. Run the pipeline: `python load.py`

## 💡 What I Learned
- How to build an ETL pipeline from scratch using Python
- Data cleaning techniques using Pandas
- Loading and querying structured data with SQL
- Documenting technical projects for collaboration