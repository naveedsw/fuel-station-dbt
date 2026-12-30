"""Checks that the dashboard data matches the dbt models and that the page opens without errors."""
import duckdb
import pandas as pd
from streamlit.testing.v1 import AppTest

keys = ["month_start", "station_label", "product"]
db = duckdb.connect("target/workspace.duckdb", read_only=True)
built = db.execute("select * from fuel_dbt.rpt_station_month").df()
saved = pd.read_csv("app/rpt_station_month.csv")
for table in (built, saved):
    table["month_start"] = pd.to_datetime(table["month_start"]).astype("datetime64[ns]")
    table["revenue"] = table["revenue"].astype(float)
built = built.sort_values(keys, ignore_index=True)
saved = saved.sort_values(keys, ignore_index=True)[built.columns]
pd.testing.assert_frame_equal(built, saved, check_dtype=False, atol=0.01)
print("Dashboard data matches the dbt models:", len(saved), "rows")

app = AppTest.from_file("../app/dashboard.py", default_timeout=60).run()
assert not app.exception, app.exception
print("Dashboard opens:", [f"{m.label} {m.value}" for m in app.metric])
