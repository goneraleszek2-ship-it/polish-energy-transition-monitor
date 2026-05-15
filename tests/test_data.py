import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/processed")

def test_csv_files_not_empty():
    files = list(DATA_DIR.glob("*.csv"))
    assert len(files) > 0, "Brak plików CSV"
    for f in files:
        df = pd.read_csv(f, index_col=0, parse_dates=True)
        assert not df.empty, f"Plik {f.name} jest pusty"
        for col in ["wind", "solar", "coal"]:
            if col in df.columns:
                assert (df[col] >= 0).all(), f"Ujemne wartości w {col}"
