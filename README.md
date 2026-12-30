# Fuel station analytics: Databricks, dbt and Power BI

[![dbt checks](https://github.com/naveedsw/fuel-station-dbt/actions/workflows/ci.yml/badge.svg)](https://github.com/naveedsw/fuel-station-dbt/actions/workflows/ci.yml)

An end-to-end project for a fictional company with 10 fuel stations. **All data is simulated.**

**Live dashboard:** https://naveed-fuel-dashboard.streamlit.app

```mermaid
flowchart LR
    csv[4 CSV files] --> raw[Databricks raw tables]
    raw --> stg[dbt staging] --> int[dbt intermediate] --> marts[dbt marts]
    marts --> pbi[Power BI report]
    marts --> web[Streamlit dashboard]
```

## What it answers
- How much fuel is sold, and which stations are below target?
- Is any fuel going missing?

## What it found
- **Missing fuel:** Highway station in Hyderabad lost about 1.8% of its diesel every month from August to November 2026, 6,810 litres in total. Across all stations the loss is only 0.05% of diesel sold in 2026, so the total hides the problem.
- **Below target:** Susan Road in Faisalabad reached 91.8% of its 2026 target. Every other station was above 105%.

## Power BI report

![Sales page with revenue, litres, target and growth](images/sales-page.jpg)

![Stock page showing the diesel loss at one station](images/stock-page.jpg)

Open `fuel-station-dashboard-design.pbix` in Power BI Desktop to use the filters.

## What dbt does
- Cleans station codes and product names, and removes duplicate rows
- Compares expected stock with measured stock
- Builds fact and dimension tables for Power BI
- Warns when a station loses more than 1% of a product in a month

## Automatic checks (CI/CD)
- **CI:** on every change to `main` and every pull request, GitHub Actions builds all the models, runs the 14 tests and opens the web dashboard. It uses a temporary DuckDB database, so it needs no password.
- **CD:** Streamlit updates the live dashboard when `main` changes. Databricks is updated by running `dbt build`.

## Run it
1. Upload the files in `data/` to the `workspace.fuel_raw` schema in Databricks, one file at a time. Name each table after its file.
2. Copy `profiles.example.yml` to `~/.dbt/profiles.yml` and add your connection details.
3. Run `pip install dbt`, then `dbt build`. One warning is expected: it is the stock loss that the project is designed to find.

4. Run the web dashboard with `pip install -r requirements.txt` and `streamlit run app/dashboard.py`.

`generate_data.py` creates the data again. It needs `numpy` and `pandas`.
