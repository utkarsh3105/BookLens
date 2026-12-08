
import pandas as pd
from pathlib import Path
from decimal import Decimal
from database.db_connection import get_connection

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_FILE = BASE_DIR / "data" / "books_cleaned.csv"


def import_books():

    df = pd.read_csv(
        CSV_FILE,
        dtype={"upc": str}
    )

    records = []

    for row in df.itertuples(index=False):

        records.append((
            row.upc,
            row.title,
            Decimal(str(row.price)),
            row.currency,
            int(row.rating),
            row.category,
            row.availability,
            int(row.stock_quantity),
            row.product_url
        ))

    query = """
        INSERT INTO books (
            upc, title, price, currency,
            rating, category, availability,
            stock_quantity, product_url
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        AS incoming

        ON DUPLICATE KEY UPDATE
            title = incoming.title,
            price = incoming.price,
            currency = incoming.currency,
            rating = incoming.rating,
            category = incoming.category,
            availability = incoming.availability,
            stock_quantity = incoming.stock_quantity,
            product_url = incoming.product_url
    """

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.executemany(query, records)
        connection.commit()

        print("Import completed successfully!")
        print(f"Records processed: {len(records)}")

        cursor.execute("SELECT COUNT(*) FROM books")
        total = cursor.fetchone()[0]

        print(f"Total books in database: {total}")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    import_books()
