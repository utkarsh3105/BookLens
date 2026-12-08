
from scrapers.book_scraper import scrape_books
import requests


def main():
    print("=" * 50)
    print("BookLens - Book Market Intelligence System")
    print("=" * 50)

    try:
        books = scrape_books()

        print(f"\nTotal books extracted: {len(books)}\n")

        for index, book in enumerate(books, start=1):
            print(f"Book {index}")
            print(f"Title: {book['title']}")
            print(f"Price: £{book['price']:.2f}")
            print(f"Rating: {book['rating']}/5")
            print(f"Availability: {book['availability']}")
            print("-" * 50)

    except requests.RequestException as error:
        print(f"Scraping failed: {error}")


if __name__ == "__main__":
    main()
