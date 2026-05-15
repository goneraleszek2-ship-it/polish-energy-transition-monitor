from pathlib import Path
import requests
import pandas as pd
from datetime import date, timedelta
from src.etl.fetch_pse import fetch_generation_mix

DATA_DIR = Path("data/processed")

def run_pse_etl(start_date: date, end_date: date, session: requests.Session) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for single_date in pd.date_range(start_date, end_date):
        date_obj = single_date.date()
        try:
            df = fetch_generation_mix(session, target_date=date_obj)
        except Exception as e:
            print(f"Błąd pobierania dla {date_obj}: {e}")
            continue
        if df.empty:
            continue
        file_name = f"generation_{date_obj.isoformat()}.csv"
        df.to_csv(DATA_DIR / file_name)
        print(f"Zapisano {file_name}")

if __name__ == "__main__":
    s = requests.Session()
    end = date.today()
    start = end - timedelta(days=7)
    run_pse_etl(start, end, s)
