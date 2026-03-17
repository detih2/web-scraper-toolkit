"""Dynamic page scraper using Playwright for JavaScript-rendered content."""

import logging
from typing import Any, Self

from playwright.async_api import Browser, Page, async_playwright

from scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class DynamicScraper(BaseScraper):
    """
    Scraper for JavaScript-rendered pages using headless Chromium.

    Use as an async context manager:
        async with DynamicScraper() as scraper:
            page = await scraper.goto("https://example.com")
            items = await scraper.extract_all(page, ...)
    """

    def __init__(self, headless: bool = True, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.headless = headless
        self._browser: Browser | None = None
        self._playwright: Any = None

    async def __aenter__(self) -> Self:
        """Start Playwright and launch browser."""
        self._playwright = await async_playwright().start()
        self._browser = await self._playwright.chromium.launch(
            headless=self.headless,
        )
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Close browser and stop Playwright."""
        if self._browser:
            await self._browser.close()
        if self._playwright:
            await self._playwright.stop()

    async def fetch(self, url: str) -> str:
        """Fetch a page and return its HTML content."""
        page = await self.goto(url)
        content = await page.content()
        await page.close()
        return content

    async def goto(self, url: str, wait_until: str = "networkidle") -> Page:
        """
        Navigate to a URL and return the Page object.

        Args:
            url: Target URL.
            wait_until: Navigation wait strategy ('load', 'domcontentloaded', 'networkidle').
        """
        assert self._browser is not None, "Use DynamicScraper as async context manager"

        context = await self._browser.new_context(
            user_agent=self.user_agent,
        )
        page = await context.new_page()
        await page.goto(url, wait_until=wait_until)  # type: ignore[arg-type]
        return page

    async def scroll_to_bottom(self, page: Page, pause: float = 1.0) -> None:
        """Scroll the page to the bottom to trigger lazy-loaded content."""
        prev_height = 0
        while True:
            curr_height = await page.evaluate("document.body.scrollHeight")
            if curr_height == prev_height:
                break
            prev_height = curr_height
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await page.wait_for_timeout(int(pause * 1000))

    async def extract_all(
        self,
        page: Page,
        item_selector: str,
        field_map: dict[str, str],
    ) -> list[dict[str, str]]:
        """
        Extract structured data from a page using CSS selectors.

        Args:
            page: Playwright Page object.
            item_selector: CSS selector for item containers.
            field_map: Mapping of field_name -> CSS selector for inner elements.

        Returns:
            List of dicts with extracted text content.
        """
        items: list[dict[str, str]] = []

        containers = await page.query_selector_all(item_selector)
        for container in containers:
            item: dict[str, str] = {}
            for field_name, selector in field_map.items():
                el = await container.query_selector(selector)
                item[field_name] = (await el.text_content() or "").strip() if el else ""
            items.append(item)

        return items
