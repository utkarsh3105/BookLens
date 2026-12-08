
# BookLens – Book Market Intelligence System

BookLens is an end-to-end data extraction, processing,
storage, and analytics platform built using Python.

## Features

- Automated web scraping using BeautifulSoup and Scrapy
- Pagination-based crawling across 50 catalogue pages
- Extraction of 1,000 book records across 50 categories
- CSS selectors and XPath-based data extraction
- Data cleaning and validation using Pandas
- MySQL integration with bulk upsert operations
- Interactive Streamlit analytics dashboard
- Search, category, rating, and price filters
- CSV and JSON data export
- Environment-based database configuration

## Technology Stack

Python, Requests, BeautifulSoup, Scrapy, Pandas,
MySQL, Streamlit, XPath, CSS Selectors

## Data Pipeline

Website → Web Scraping → Raw Data → Data Cleaning
→ MySQL Database → Analytics Dashboard

## Dataset Summary

| Metric | Value |
|---|---|
| Total Books | 1,000 |
| Categories | 50 |
| Missing Values | 0 |
| Duplicate URLs | 0 |
| Average Price | GBP 35.07 |

## Project Structure

    BookLens/
    ├── scrapers/
    ├── database/
    ├── utils/
    ├── data/
    ├── .streamlit/
    ├── app.py
    ├── main.py
    ├── requirements.txt
    ├── .env.example
    └── README.md

## Installation

Create a virtual environment and install dependencies:

    python -m venv .venv
    pip install -r requirements.txt

Activate the virtual environment before installing
dependencies.

Copy .env.example to .env and configure your local
MySQL credentials.

## Running the Project

Extract book details:

    scrapy runspider scrapers/books_spider.py -O data/books_detailed.csv

Clean the dataset:

    python utils/data_cleaner.py

Initialize the database:

    python database/setup_database.py

Import the records:

    python -m database.import_books

Launch the dashboard:

    python -m streamlit run app.py

## Data Source

https://books.toscrape.com/

This project uses a demonstration website designed
for web scraping practice. Its data is not intended
to represent actual commercial market conditions.

## Author

Utkarsh Gupta
