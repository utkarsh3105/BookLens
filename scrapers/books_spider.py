
import scrapy


class BooksSpider(scrapy.Spider):

    name = "booklens"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    custom_settings = {
        "ROBOTSTXT_OBEY": True,
        "DOWNLOAD_DELAY": 0.5,
        "CONCURRENT_REQUESTS_PER_DOMAIN": 4,
        "RETRY_TIMES": 2,
        "DOWNLOAD_TIMEOUT": 30,
        "LOG_LEVEL": "INFO",
        "FEED_EXPORT_ENCODING": "utf-8",
        "MEMUSAGE_ENABLED": False,
        "TELNETCONSOLE_ENABLED": False
    }

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    def parse(self, response):

        for book in response.css("article.product_pod"):

            product_url = book.css(
                "h3 a::attr(href)"
            ).get()

            if product_url:
                yield response.follow(
                    product_url,
                    callback=self.parse_book
                )

        next_page = response.css(
            "li.next a::attr(href)"
        ).get()

        if next_page:
            yield response.follow(
                next_page,
                callback=self.parse
            )

    def parse_book(self, response):

        rating_class = response.css(
            "p.star-rating::attr(class)"
        ).get(default="")

        rating = next(
            (self.rating_map[c]
             for c in rating_class.split()
             if c in self.rating_map),
            None
        )

        yield {
            "title": response.css(
                "div.product_main h1::text"
            ).get(),

            "price": response.css(
                "div.product_main p.price_color::text"
            ).get(),

            "currency": "GBP",

            "rating": rating,

            "category": response.css(
                "ul.breadcrumb li:nth-child(3) a::text"
            ).get(),

            "availability": response.xpath(
                'normalize-space(//div[contains(@class, "product_main")]//p[contains(@class, "availability")])'
            ).get(),

            "upc": response.xpath(
                '//th[text()="UPC"]/following-sibling::td/text()'
            ).get(),

            "product_url": response.url
        }
