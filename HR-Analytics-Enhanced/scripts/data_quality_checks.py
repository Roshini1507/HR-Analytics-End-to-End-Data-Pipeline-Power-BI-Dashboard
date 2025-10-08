"""
data_quality_checks.py
Run basic data quality checks and output a report.
Checks:
- Missing values per column
- Duplicate employee IDs
- Salary outliers (IQR method)
"""

import pandas as pd
import numpy as np

def run_checks(input_csv="data/processed/hr_cleaned.csv", report_path="data/quality_report.txt"):
    df = pd.read_csv(input_csv)
    lines = []
    lines.append("Data Quality Report\nGenerated: " + pd.Timestamp.now().isoformat() + "\n")
    lines.append("1) Missing values per column:")
    miss = df.isna().sum()
    lines.extend([f" - {col}: {int(cnt)}" for col, cnt in miss.items()])

    # Duplicate detection (attempt common id columns)
    id_cols = [c for c in df.columns if 'id' in c.lower()]
    if id_cols:
        lines.append("\n2) Duplicate ID checks:")
        for col in id_cols:
            dup = df[df.duplicated(subset=[col], keep=False)]
            lines.append(f" - {col}: {len(dup)} duplicates")
    else:
        lines.append("\n2) Duplicate ID checks: No obvious ID column found.")

    # Salary outliers
    sal_cols = [c for c in df.columns if 'salary' in c.lower()]
    if sal_cols:
        col = sal_cols[0]
        s = df[col].dropna().astype(float)
        q1 = s.quantile(0.25)
        q3 = s.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        outliers = s[(s < lower) | (s > upper)]
        lines.append(f"\n3) Salary outliers for column {col}: {len(outliers)} records")
    else:
        lines.append("\n3) Salary outliers: No salary column found.")

    # Write report
    with open(report_path, "w") as f:
        f.write("\n".join(lines))
    print("Quality report written to", report_path)

if __name__ == "__main__":
    run_checks()
