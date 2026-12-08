
import os
import mysql.connector
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = connection.cursor()

try:
    schema = (BASE_DIR / "database" / "schema.sql").read_text(
        encoding="utf-8"
    )

    for statement in schema.split(";"):
        if statement.strip():
            cursor.execute(statement)

    connection.commit()

    print("Database created successfully!")
    print("Books table created successfully!")

finally:
    cursor.close()
    connection.close()
