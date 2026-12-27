from pathlib import Path
import pandas as pd

source = Path("data/clean/tickets.csv")
output = Path("outputs")
output.mkdir(exist_ok=True)

if not source.exists():
    print("Tickets file not found. Source data is still needed.")
    raise SystemExit(1)

df = pd.read_csv(source)

print("Total ticket records:", len(df))
print("\nColumn summaries:")
print(df.describe(include="all").to_string())

numeric = df.select_dtypes(include="number")

if not numeric.empty:
    numeric.describe().to_csv(output / "descriptives.csv")
    print("\nSaved outputs/descriptives.csv")
else:
    print("\nNo numeric columns available for descriptive statistics.")