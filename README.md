# HR-Analytics-Enhanced

This repository is an end-to-end HR analytics project demonstrating Data Engineering + Business Intelligence skills.
It includes:
- ETL pipeline scripts (Python)
- Data quality checks
- A simple star-schema data model (SQLite)
- Power BI dashboard (original .pbix copied to dashboards/)
- Diagrams documenting the workflow

## Structure

```
HR-Analytics-Enhanced/
│
├─ data/
│   ├─ raw/                  # original uploads (hr-data.xlsx)
│   ├─ processed/            # processed CSV and SQLite DB
│   └─ quality_report.txt
│
├─ scripts/
│   ├─ hr_etl_pipeline.py
│   ├─ data_quality_checks.py
│   └─ advanced_sql_queries.sql
│
├─ dashboards/
│   ├─ HR_Analytics.pbix
│   └─ screenshots/
│
├─ diagrams/
│   ├─ etl_flow.png
│   └─ hr_star_schema.png
│
└─ README.md
```

## How to run

1. Install Python (3.8+), pip, and required packages:
```bash
pip install pandas matplotlib openpyxl sqlite3
```
2. Run ETL:
```bash
python scripts/hr_etl_pipeline.py --input data/raw/hr-data.xlsx --out data/processed/hr_cleaned.db
```
3. Run data quality checks:
```bash
python scripts/data_quality_checks.py
```
4. Open `dashboards/HR_Analytics.pbix` in Power BI Desktop and connect to `data/processed/hr_cleaned.db` (SQLite).

## What was added
- Automated ETL script (`scripts/hr_etl_pipeline.py`)
- Data quality checker (`scripts/data_quality_checks.py`) which outputs `data/quality_report.txt`
- Example SQL queries using window functions (`scripts/advanced_sql_queries.sql`)
- Simple star-schema tables populated in SQLite (`data/processed/hr_cleaned.db`)
- Diagrams demonstrating ETL flow and star schema (in `diagrams/`)
- Original Power BI dashboard copied into `dashboards/`

## Notes & Next Steps
- The ETL is intentionally simple and commented for clarity. For production, consider adding:
  - Logging, retries, config files
  - Unit tests and CI (GitHub Actions)
  - Data validation frameworks (Great Expectations)
  - Containerization (Docker)
