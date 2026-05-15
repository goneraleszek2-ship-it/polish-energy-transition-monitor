import requests
import pandas as pd
from datetime import date
from typing import Optional

def fetch_generation_mix(session: requests.Session, target_date: Optional[date] = None) -> pd.DataFrame:
    if target_date is None:
        target_date = date.today()
    url = "https://api.raporty.pse.pl/api/pl/generation/mix"
    params = {"date": target_date.isoformat()}
    resp = session.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()
    items = data.get("items", [])
    df = pd.DataFrame(items)
    if df.empty:
        return df
    df["timestamp"] = pd.to_datetime(df["date"] + " " + df["hour"], utc=True)
    df = df.set_index("timestamp")
    source_cols = ["wind", "solar", "gas", "coal", "biomass", "hydro", "other"]
    return df[[c for c in source_cols if c in df.columns]]
