"""
Example: Scrape job listings from a demo job board.

Demonstrates multi-page static scraping with structured data extraction.
Exports results to JSON.
"""

import asyncio
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scrapers.static_scraper import StaticScraper

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

URL = "https://realpython.github.io/fake-jobs/"


async def main() -> None:
    """Scrape fake job listings for demonstration."""
    scraper = StaticScraper(delay_range=(0.5, 1.0))

    logger.info("Scraping job listings from %s", URL)
    html = await scraper.fetch(URL)

    jobs = scraper.parse_all(html, "div.card-content", {
        "title": "h2.title::text",
        "company": "h3.subtitle::text",
        "location": "p.location::text",
    })

    await scraper.close()

    output_path = "output/jobs.json"
    scraper.to_json(jobs, output_path)
    logger.info("Done! Scraped %d jobs → %s", len(jobs), output_path)


if __name__ == "__main__":
    asyncio.run(main())
