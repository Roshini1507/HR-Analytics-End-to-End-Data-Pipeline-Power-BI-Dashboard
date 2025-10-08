"""
hr_etl_pipeline.py
Extract -> Transform -> Load pipeline for HR data.
Generates processed CSV and SQLite DB. Designed to be runnable as:
python hr_etl_pipeline.py --input data/raw/hr-data.xlsx --out data/processed/hr_cleaned.db
"""

import argparse
import pandas as pd
import sqlite3
from datetime import datetime

def transform(df):
    today = pd.to_datetime("today")
    # Normalize column names
    df.columns = [c.strip().replace(" ", "_") for c in df.columns]
    # Try parsing DOB and DOJ
    dob = next((c for c in df.columns if "birth" in c.lower() or "dob" in c.lower()), None)
    doj = next((c for c in df.columns if "join" in c.lower() or "joining" in c.lower()), None)
    if dob:
        df[dob] = pd.to_datetime(df[dob], errors="coerce")
        df["Age"] = (today - df[dob]).dt.days // 365
    else:
        df["Age"] = pd.NA
    if doj:
        df[doj] = pd.to_datetime(df[doj], errors="coerce")
        df["TenureYears"] = ((today - df[doj]).dt.days / 365).round(2)
    else:
        df["TenureYears"] = pd.NA
    # Additional cleaning steps can be added here
    return df

def load_to_sqlite(df, db_path):
    conn = sqlite3.connect(db_path)
    df.to_sql("dim_employee_raw", conn, if_exists="replace", index=False)
    conn.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/raw/hr-data.xlsx")
    parser.add_argument("--out", default="data/processed/hr_cleaned.db")
    args = parser.parse_args()

    df = pd.read_excel(args.input)
    df_clean = transform(df)
    # save CSV
    df_clean.to_csv("data/processed/hr_cleaned.csv", index=False)
    load_to_sqlite(df_clean, args.out)
    print("ETL complete. Outputs in data/processed/")

if __name__ == "__main__":
    main()
