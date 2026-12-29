"""Hosted dashboard for the fuel station project. Run: streamlit run app/dashboard.py"""
from pathlib import Path

import pandas as pd
import streamlit as st

DATA = Path(__file__).parent / "rpt_station_month.csv"

st.set_page_config(page_title="Fuel Station Sales", layout="wide")


@st.cache_data
def load():
    return pd.read_csv(DATA, parse_dates=["month_start"])


data = load()
st.title("Fuel Station Sales Dashboard")
st.caption("Simulated data for a fictional company. Built with Databricks, dbt and Streamlit.")

# ---------- filters ----------
years = sorted(data.month_start.dt.year.unique(), reverse=True)
year = st.sidebar.selectbox("Year", years)
product = st.sidebar.selectbox("Product", ["All", *sorted(data["product"].unique())])
view = data[data.month_start.dt.year == year]
if product != "All":
    view = view[view["product"] == product]

# ---------- main numbers ----------
litres, target = view.sold_litres.sum(), view.target_litres.sum()
a, b, c, d = st.columns(4)
a.metric("Revenue (PKR)", f"{view.revenue.sum() / 1e9:.2f} bn")
b.metric("Litres sold", f"{litres / 1e6:.1f} m")
c.metric("Target reached", f"{litres / target:.1%}")
d.metric("Stock difference", f"{view.stock_difference_litres.sum():,.0f} L")

# ---------- charts ----------
left, right = st.columns(2)
with left:
    st.subheader("Litres sold by month")
    monthly = view.groupby("month_start", as_index=False).sold_litres.sum()
    monthly["month"] = monthly.month_start.dt.strftime("%Y-%m")
    st.bar_chart(monthly, x="month", y="sold_litres", x_label="Month", y_label="Litres")

stations = view.groupby("station_label", as_index=False)[["sold_litres", "target_litres"]].sum()
stations["target_reached"] = 100 * stations.sold_litres / stations.target_litres
with right:
    st.subheader("Target reached by station (%)")
    st.bar_chart(stations, x="station_label", y="target_reached", horizontal=True,
                 x_label="", y_label="Percent of target")

# ---------- stock alerts ----------
st.subheader("Stock alerts (over 1% missing)")
alerts = view[view.stock_difference_litres < -0.01 * view.sold_litres].copy()
if alerts.empty:
    st.success("No alerts for this selection.")
else:
    alerts["Month"] = alerts.month_start.dt.strftime("%Y-%m")
    alerts["Missing %"] = (-100 * alerts.stock_difference_litres / alerts.sold_litres).round(2)
    alerts["Missing litres"] = -alerts.stock_difference_litres
    st.dataframe(alerts.rename(columns={"station_label": "Station", "product": "Product"})[
        ["Month", "Station", "Product", "Missing litres", "Missing %"]], hide_index=True)
