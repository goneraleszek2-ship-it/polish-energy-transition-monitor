# Polish Energy Transition Monitor

Data pipeline and dashboard monitoring Polish electricity market data
from PSE (Polskie Sieci Elektroenergetyczne) public API.

## What it does

Fetches and visualizes two data streams from PSE API:

  rce-pln    15-minute electricity market prices (PLN/MWh)
  pdgsz      PSE grid recommendations (Kompas Energetyczny)

## Stack

  Python 3.13    Core language
  requests       PSE API client
  pandas         Data processing
  Dash           Interactive dashboard
  Plotly         Visualizations
  pytest         Tests

## Project Structure

  src/etl/fetch_pse.py    PSE API client
  src/etl/etl_pse.py      ETL pipeline - fetches and saves CSV
  src/dashboard/app.py    Dash dashboard (3 tabs)
  tests/test_data.py      Data quality tests
  data/processed/         CSV files per day

## API

PSE public API (no auth required):
  https://api.raporty.pse.pl/api/rce-pln
  https://api.raporty.pse.pl/api/pdgsz

## Quickstart

  pip install requests pandas dash plotly
  python src/etl/etl_pse.py     fetch last 7 days
  python src/dashboard/app.py   start dashboard at localhost:8050

## Status

  ETL pipeline: implemented, needs endpoint fix (generation/mix unavailable)
  Dashboard: implemented, awaiting real data
  Tests: implemented

## Roadmap

  [ ] Fix ETL to use rce-pln endpoint instead of generation/mix
  [ ] Add ENTSO-E integration for generation mix data (token required)
  [ ] Deploy dashboard to Render
  [ ] Add GitHub Actions CI

## Author

Leszek Gonera
AML Analyst | Data Engineering | Python | RegTech

https://github.com/goneraleszek2-ship-it
