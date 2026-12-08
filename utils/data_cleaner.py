
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

INPUT_FILE = DATA_DIR / "books_detailed.csv"
OUTPUT_CSV = DATA_DIR / "books_cleaned.csv"
OUTPUT_JSON = DATA_DIR / "books_cleaned.json"


def clean_data():

    df = pd.read_csv(INPUT_FILE)

    print(f"Raw records: {len(df)}")

    # Remove duplicate records
    df = df.drop_duplicates(
        subset=["product_url"]
    ).copy()

    # Clean text columns
    text_columns = [
        "title", "category", "availability", "upc"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert price to numeric format
    df["price"] = pd.to_numeric(
        df["price"].astype("string").str.replace(
            "£", "", regex=False
        ),
        errors="coerce"
    )

    # Convert rating to numeric format
    df["rating"] = pd.to_numeric(
        df["rating"], errors="coerce"
    )

    # Extract available stock quantity
    df["stock_quantity"] = pd.to_numeric(
        df["availability"].str.extract(
            r"(\d+)\s+available", expand=False
        ),
        errors="coerce"
    ).astype("Int64")

    # Remove invalid records
    df = df.dropna(
        subset=["title", "price", "rating", "category"]
    )

    df = df[
        (df["price"] >= 0) &
        (df["rating"].between(1, 5))
    ].copy()

    df["rating"] = df["rating"].astype(int)

    # Sort records
    df = df.sort_values(
        by="title"
    ).reset_index(drop=True)

    # Export cleaned data
    df.to_csv(OUTPUT_CSV, index=False)

    df.to_json(
        OUTPUT_JSON,
        orient="records",
        indent=4,
        force_ascii=False
    )

    print(f"Cleaned records: {len(df)}")
    print(f"Total categories: {df['category'].nunique()}")
    print(f"Average price: GBP {df['price'].mean():.2f}")
    print(f"Duplicate URLs: {df['product_url'].duplicated().sum()}")

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nData successfully exported.")
    print(OUTPUT_CSV)
    print(OUTPUT_JSON)

    return df


if __name__ == "__main__":
    clean_data()
