from pathlib import Path
import pandas as pd

DATA = Path("data")
OUTPUT = DATA / "clean"
OUTPUT.mkdir(parents=True, exist_ok=True)

files = {
    "subscribers": DATA / "raw_subscribers.csv",
    "tickets": DATA / "ticket_store.json",
    "monthly_usage": DATA / "monthly_usage.csv",
}

for name, path in files.items():
    if not path.exists():
        print(f"Missing source file: {path}")
        continue

    try:
        if path.suffix == ".json":
            df = pd.read_json(path)
        else:
            df = pd.read_csv(path)

        df.to_csv(OUTPUT / f"{name}.csv", index=False)
        print(f"Saved {name}: {len(df)} rows")
    except Exception as error:
        print(f"Could not process {name}: {error}")