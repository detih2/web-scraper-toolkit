"""Static page scraper using httpx + BeautifulSoup."""

import logging
from typing import Any

import httpx
from bs4 import BeautifulSoup, Tag

from scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class StaticScraper(BaseScraper):
    """
    Scraper for static HTML pages.

    Uses httpx for async HTTP requests and BeautifulSoup for parsing.
    Includes automatic retries, User-Agent rotation, and configurable delays.
    """

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        """Lazy-initialize the HTTP client."""
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(
                timeout=30.0,
                follow_redirects=True,
            )
        return self._client

    async def close(self) -> None:
        """Close the HTTP client."""
        if self._client and not self._client.is_closed:
            await self._client.aclose()

    async def fetch(self, url: str) -> str:
        """
        Fetch a URL and return the HTML content.

        Retries on failure with exponential backoff.
        """
        client = await self._get_client()

        for attempt in range(1, self.max_retries + 1):
            try:
                response = await client.get(
                    url,
                    headers={"User-Agent": self.user_agent},
                )
                response.raise_for_status()
                return response.text
            except httpx.HTTPError as e:
                logger.warning("Attempt %d/%d failed for %s: %s", attempt, self.max_retries, url, e)
                if attempt < self.max_retries:
                    await self.delay()

        raise httpx.HTTPError(f"Failed to fetch {url} after {self.max_retries} attempts")

    def parse(self, html: str, selector: str) -> Tag | None:
        """Parse HTML and return the first matching element."""
        soup = BeautifulSoup(html, "lxml")
        return soup.select_one(selector)

    def parse_all(
        self,
        html: str,
        item_selector: str,
        field_map: dict[str, str],
    ) -> list[dict[str, str]]:
        """
        Parse multiple items from HTML using CSS selectors.

        Args:
            html: Raw HTML string.
            item_selector: CSS selector for each item container.
            field_map: Mapping of field_name -> CSS selector.
                       Use '::text' suffix for text content,
                       '::attr(name)' for attributes.

        Returns:
            List of dicts with extracted data.
        """
        soup = BeautifulSoup(html, "lxml")
        items: list[dict[str, str]] = []

        for container in soup.select(item_selector):
            item: dict[str, str] = {}
            for field_name, selector in field_map.items():
                item[field_name] = self._extract(container, selector)
            items.append(item)

        return items

    @staticmethod
    def _extract(container: Tag, selector: str) -> str:
        """Extract text or attribute from an element using a selector."""
        if "::attr(" in selector:
            sel, attr = selector.rsplit("::attr(", 1)
            attr = attr.rstrip(")")
            el = container.select_one(sel)
            return el.get(attr, "") if el else ""  # type: ignore[return-value]

        if selector.endswith("::text"):
            sel = selector.replace("::text", "")
            el = container.select_one(sel)
            return el.get_text(strip=True) if el else ""

        el = container.select_one(selector)
        return el.get_text(strip=True) if el else ""
