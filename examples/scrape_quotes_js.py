"""
Example: Scrape quotes.toscrape.com/js (JavaScript-rendered page).

Demonstrates Playwright-based dynamic scraping with infinite scroll.
Exports results to Excel.
"""

import asyncio
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scrapers.dynamic_scraper import DynamicScraper

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

URL = "https://quotes.toscrape.com/js/"


async def main() -> None:
    """Scrape quotes from a JS-rendered page."""
    async with DynamicScraper(headless=True, delay_range=(1.0, 2.0)) as scraper:
        logger.info("Navigating to %s", URL)
        page = await scraper.goto(URL)

        quotes = await scraper.extract_all(page, "div.quote", {
            "text": "span.text",
            "author": "small.author",
            "tags": "div.tags",
        })

        await page.close()

    output_path = "output/quotes.xlsx"
    scraper.to_excel(quotes, output_path)
    logger.info("Done! Scraped %d quotes → %s", len(quotes), output_path)


if __name__ == "__main__":
    asyncio.run(main())
