from pathlib import Path
import pandas as pd

folder = Path("data/clean")
folder.mkdir(parents=True, exist_ok=True)

for filename in ["subscribers.csv", "tickets.csv", "monthly_usage.csv"]:
    path = folder / filename

    if not path.exists():
        print(f"Waiting for {filename}")
        continue

    df = pd.read_csv(path)

    before = len(df)
    df = df.drop_duplicates()
    df = df.dropna(how="all")

    df.to_csv(path, index=False)

    print(f"{filename}: {before} rows before cleaning, {len(df)} after.")