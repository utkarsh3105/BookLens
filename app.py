
import streamlit as st
import pandas as pd
from database.db_connection import get_connection


st.set_page_config(
    page_title="BookLens | Market Intelligence",
    page_icon="📚",
    layout="wide"
)


@st.cache_data(ttl=300)
def load_data():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT title, price, currency,
                   rating, category, availability,
                   stock_quantity, upc, product_url
            FROM books
            ORDER BY title
        """)

        df = pd.DataFrame(cursor.fetchall())

        if not df.empty:
            df["price"] = df["price"].astype(float)

        return df

    finally:
        cursor.close()
        connection.close()


st.title("📚 BookLens")
st.caption("Book Market Intelligence & Analytics System")

try:
    df = load_data()

except Exception:
    st.error("Unable to connect to the database.")
    st.stop()

if df.empty:
    st.warning("No books found. Import the dataset first.")
    st.stop()


# Sidebar filters

st.sidebar.header("Explore Books")

search = st.sidebar.text_input(
    "Search by title"
)

categories = st.sidebar.multiselect(
    "Select categories",
    sorted(df["category"].unique())
)

ratings = st.sidebar.multiselect(
    "Select ratings",
    [1, 2, 3, 4, 5]
)

price_range = st.sidebar.slider(
    "Price range (£)",
    min_value=0.0,
    max_value=float(df["price"].max()),
    value=(0.0, float(df["price"].max()))
)

if st.sidebar.button("Refresh data"):
    st.cache_data.clear()
    st.rerun()


# Apply filters

filtered = df.copy()

if search:
    filtered = filtered[
        filtered["title"].str.contains(
            search,
            case=False,
            regex=False,
            na=False
        )
    ]

if categories:
    filtered = filtered[
        filtered["category"].isin(categories)
    ]

if ratings:
    filtered = filtered[
        filtered["rating"].isin(ratings)
    ]

filtered = filtered[
    filtered["price"].between(*price_range)
]


# KPI metrics

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Books",
    f"{len(filtered):,}"
)

col2.metric(
    "Categories",
    filtered["category"].nunique()
)

col3.metric(
    "Average Price",
    f"£{filtered['price'].mean():.2f}"
    if not filtered.empty else "N/A"
)

col4.metric(
    "Average Rating",
    f"{filtered['rating'].mean():.2f}/5"
    if not filtered.empty else "N/A"
)

st.divider()

if filtered.empty:
    st.info("No books match the selected filters.")
    st.stop()


# Analytics

st.subheader("Market Overview")

left, right = st.columns(2)

with left:

    st.markdown("**Top 10 Book Categories**")

    category_counts = (
        filtered["category"]
        .value_counts()
        .head(10)
    )

    st.bar_chart(category_counts)

with right:

    st.markdown("**Rating Distribution**")

    rating_counts = (
        filtered["rating"]
        .value_counts()
        .reindex([1, 2, 3, 4, 5], fill_value=0)
    )

    st.bar_chart(rating_counts)


left, right = st.columns(2)

with left:

    st.markdown("**Average Price by Category**")

    average_prices = (
        filtered.groupby("category")["price"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(average_prices)

with right:

    st.markdown("**Stock by Category**")

    stock = (
        filtered.groupby("category")["stock_quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(stock)


# Book catalogue

st.divider()

st.subheader("Book Catalogue")

st.caption(
    f"Showing {len(filtered):,} matching books"
)

st.dataframe(
    filtered[
        [
            "title",
            "category",
            "price",
            "rating",
            "stock_quantity",
            "product_url"
        ]
    ],
    column_config={
        "title": "Book Title",
        "category": "Category",
        "price": st.column_config.NumberColumn(
            "Price (£)",
            format="£%.2f"
        ),
        "rating": "Rating",
        "stock_quantity": "Stock",
        "product_url": st.column_config.LinkColumn(
            "Product Link",
            display_text="View Book"
        )
    },
    hide_index=True,
    use_container_width=True
)


# Export data

st.subheader("Export Data")

col1, col2 = st.columns(2)

with col1:

    st.download_button(
        "Download CSV",
        filtered.to_csv(index=False).encode("utf-8"),
        file_name="booklens_export.csv",
        mime="text/csv"
    )

with col2:

    st.download_button(
        "Download JSON",
        filtered.to_json(
            orient="records",
            indent=4,
            force_ascii=False
        ),
        file_name="booklens_export.json",
        mime="application/json"
    )


st.divider()

st.caption(
    "BookLens | Python • Scrapy • Pandas • MySQL • Streamlit"
)

st.caption(
    "Data source: Books to Scrape — demonstration dataset"
)
