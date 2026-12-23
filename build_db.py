"""Builds pharma_data.db from the CSVs. Run from the repository root."""
import sqlite3
from pathlib import Path

import pandas as pd

Path("pharma_data.db").unlink(missing_ok=True)
con = sqlite3.connect("pharma_data.db")
con.executescript(Path("sql_queries/01_schema_and_views.sql").read_text(encoding="utf-8"))
for table in ["doctors", "reps", "visits"]:
    pd.read_csv(f"data/{table}.csv").to_sql(table, con, if_exists="append", index=False)
con.commit()
con.close()
print("pharma_data.db created")
