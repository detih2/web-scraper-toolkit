"""Abstract base class for all scrapers."""

import asyncio
import logging
import random
from abc import ABC, abstractmethod
from typing import Any

from dotenv import load_dotenv
from fake_useragent import UserAgent

load_dotenv()

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """
    Base scraper with shared functionality: delays, user-agent rotation, retries.
    """

    def __init__(
        self,
        delay_range: tuple[float, float] = (1.0, 3.0),
        max_retries: int = 3,
        rotate_ua: bool = True,
    ) -> None:
        self.delay_range = delay_range
        self.max_retries = max_retries
        self._ua = UserAgent() if rotate_ua else None

    @property
    def user_agent(self) -> str:
        """Return a random or fixed User-Agent string."""
        if self._ua:
            return self._ua.random
        return "Mozilla/5.0 (compatible; WebScraperToolkit/1.0)"

    async def delay(self) -> None:
        """Wait a random amount of time between requests."""
        wait = random.uniform(*self.delay_range)
        logger.debug("Waiting %.1fs", wait)
        await asyncio.sleep(wait)

    @abstractmethod
    async def fetch(self, url: str) -> Any:
        """Fetch content from a URL."""
        ...

    def to_csv(self, data: list[dict], filepath: str) -> None:
        """Export scraped data to CSV."""
        from exporters.csv_exporter import export_csv
        export_csv(data, filepath)

    def to_excel(self, data: list[dict], filepath: str) -> None:
        """Export scraped data to Excel."""
        from exporters.excel_exporter import export_excel
        export_excel(data, filepath)

    def to_json(self, data: list[dict], filepath: str) -> None:
        """Export scraped data to JSON."""
        from exporters.json_exporter import export_json
        export_json(data, filepath)
