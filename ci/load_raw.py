"""Loads the four CSV files into a temporary DuckDB database for the automatic checks."""
from pathlib import Path

import duckdb

Path("target").mkdir(exist_ok=True)
db = duckdb.connect("target/workspace.duckdb")
db.execute("create schema if not exists fuel_raw")
for table in ["daily_sales", "stations", "products", "monthly_targets"]:
    db.execute(f"create or replace table fuel_raw.{table} as select * from read_csv('data/{table}.csv')")
    print(table, db.execute(f"select count(*) from fuel_raw.{table}").fetchone()[0], "rows")
