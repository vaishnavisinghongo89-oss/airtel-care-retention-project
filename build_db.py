import sqlite3
import pandas as pd
from pathlib import Path

database = Path("data/care.db")
database.parent.mkdir(exist_ok=True)

connection = sqlite3.connect(database)

with open("schema.sql", "r", encoding="utf-8") as file:
    connection.executescript(file.read())

tables = {
    "subscribers": "data/clean/subscribers.csv",
    "tickets": "data/clean/tickets.csv",
    "monthly_usage": "data/clean/monthly_usage.csv"
}

for table, filename in tables.items():
    df = pd.read_csv(filename)
    df.to_sql(table, connection, if_exists="replace", index=False)
    print(f"Loaded {table}: {len(df)} rows")

connection.commit()
connection.close()

print("Database created and populated successfully!")
