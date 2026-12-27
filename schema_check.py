from pathlib import Path
import pandas as pd

DATA = Path("data/clean")

required_files = [
    "subscribers.csv",
    "tickets.csv",
    "monthly_usage.csv"
]

for filename in required_files:
    file_path = DATA / filename

    if not file_path.exists():
        print(f"MISSING: {filename}")
        continue

    df = pd.read_csv(file_path)
    print(f"\n{filename}")
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print("Missing values:")
    print(df.isna().sum())