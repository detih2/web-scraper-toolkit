"""
Example: Scrape books.toscrape.com (static HTML).

Collects book titles, prices, ratings, and availability from all 50 pages.
Exports results to CSV.
"""

import asyncio
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scrapers.static_scraper import StaticScraper

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

BASE_URL = "https://books.toscrape.com/catalogue/page-{page}.html"
MAX_PAGES = 50


async def main() -> None:
    """Scrape all books from books.toscrape.com."""
    scraper = StaticScraper(delay_range=(0.5, 1.5))
    all_books: list[dict[str, str]] = []

    for page in range(1, MAX_PAGES + 1):
        url = BASE_URL.format(page=page)
        logger.info("Scraping page %d/%d...", page, MAX_PAGES)

        try:
            html = await scraper.fetch(url)
        except Exception:
            logger.warning("Failed to fetch page %d, stopping", page)
            break

        books = scraper.parse_all(html, "article.product_pod", {
            "title": "h3 a::attr(title)",
            "price": "p.price_color::text",
            "availability": "p.instock.availability::text",
        })

        all_books.extend(books)
        await scraper.delay()

    await scraper.close()

    output_path = "output/books.csv"
    scraper.to_csv(all_books, output_path)
    logger.info("Done! Scraped %d books → %s", len(all_books), output_path)


if __name__ == "__main__":
    asyncio.run(main())
