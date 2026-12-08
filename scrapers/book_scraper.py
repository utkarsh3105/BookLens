
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def scrape_books():
    response = requests.get(BASE_URL, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")

    books = []

    for product in soup.select("article.product_pod"):
        title_element = product.select_one("h3 a")

        title = title_element["title"]

        price = product.select_one(
            "p.price_color"
        ).get_text(strip=True)

        rating_classes = product.select_one(
            "p.star-rating"
        )["class"]

        rating = next(
            (RATING_MAP[c] for c in rating_classes
             if c in RATING_MAP),
            None
        )

        availability = product.select_one(
            "p.instock.availability"
        ).get_text(strip=True)

        product_url = urljoin(
            BASE_URL, title_element["href"]
        )

        books.append({
            "title": title,
            "price": float(price.replace("£", "")),
            "rating": rating,
            "availability": availability,
            "product_url": product_url
        })

    return books
