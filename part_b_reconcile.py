import sqlite3
from pathlib import Path

database = Path("data/care.db")

if not database.exists():
    print("Database not found. Run: py build_db.py")
    raise SystemExit(1)

connection = sqlite3.connect(database)

tables = ["subscribers", "tickets", "monthly_usage"]

for table in tables:
    try:
        count = connection.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]
        print(f"{table}: {count} rows")
    except sqlite3.Error as error:
        print(f"{table}: {error}")

connection.close()