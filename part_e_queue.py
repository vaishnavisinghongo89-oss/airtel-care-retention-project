from pathlib import Path
import pandas as pd

source = Path("outputs/extraction_results.csv")
output = Path("outputs")
output.mkdir(exist_ok=True)

if not source.exists():
    print("Extraction results are missing. Run the extraction workflow first.")
    raise SystemExit(1)

df = pd.read_csv(source)

if "urgency" not in df.columns:
    print("The extraction results do not contain an urgency column.")
    raise SystemExit(1)

priority = {"urgent": 0, "normal": 1, "low": 2}

df["priority"] = (
    df["urgency"].astype(str).str.lower().map(priority).fillna(3)
)

df = df.sort_values(
    ["priority"],
    ascending=True
).head(25)

df.to_csv(output / "priority_queue.csv", index=False)

print("Saved outputs/priority_queue.csv")
print("Tickets in queue:", len(df))