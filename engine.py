from pathlib import Path
import re

STORAGE = Path("databases")
STORAGE.mkdir(exist_ok=True)

file = Path("databases/hospital/database.json")
file.touch(exist_ok=True)
file.write_text("{Header of DB}")

def create_database(name):
    database = STORAGE / name

    if database.exists():
        print("Database already exists.")
        return

    database.mkdir()

    print(f"Database '{name}' created successfully.")


def execute(query):
    pattern = r"CREATE\s+DATABASE\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*;?"

    match = re.fullmatch(
        pattern,
        query.strip(),
        re.IGNORECASE
    )

    if match:
        name = match.group(1)
        create_database(name)
    else:
        print("SQL Syntax Error.")


execute("CREATE DATABASE hospital;")
execute("CREATE DATABASE library;")
execute("CREATE DATABASE sales;")