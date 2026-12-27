from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

source = Path("data/clean/tickets.csv")
output = Path("outputs")
output.mkdir(exist_ok=True)

if not source.exists():
    print("Tickets file not found. Source data is still needed.")
    raise SystemExit(1)

df = pd.read_csv(source)
numeric = df.select_dtypes(include="number")

if numeric.empty:
    print("No numeric columns available for charts.")
else:
    column = numeric.columns[0]

    plt.figure(figsize=(8, 5))
    plt.hist(df[column].dropna(), bins=20)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output / "ticket_distribution.png")
    plt.close()

    print("Chart saved in outputs/ticket_distribution.png")