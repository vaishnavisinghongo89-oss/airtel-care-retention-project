import sqlite3
from pathlib import Path

database = Path("data/care.db")
database.parent.mkdir(exist_ok=True)

connection = sqlite3.connect(database)

with open("schema.sql", "r", encoding="utf-8") as file:
    connection.executescript(file.read())

connection.commit()
connection.close()

print("Database created successfully!")