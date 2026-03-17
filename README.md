# Web Scraper Toolkit

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4-orange)
![Playwright](https://img.shields.io/badge/Playwright-async-45ba4b?logo=playwright&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

A collection of production-ready web scraping tools built with Python. Includes BeautifulSoup for static pages, Playwright for JavaScript-rendered content, and exporters for CSV, Excel, and Google Sheets.

---

## Features

- **Static Page Scraping** — Fast HTML parsing with BeautifulSoup + httpx
- **Dynamic Page Scraping** — JavaScript-rendered content via Playwright (headless Chromium)
- **Anti-Detection** — User-Agent rotation, random delays, proxy support
- **Multiple Export Formats** — CSV, Excel (.xlsx), JSON, Google Sheets
- **Ready-to-Use Examples** — Product catalog, news articles, job listings scrapers
- **Docker Support** — Run scrapers in containers with all dependencies

---

## Quick Start

### Install locally

```bash
git clone https://github.com/yourusername/web-scraper-toolkit.git
cd web-scraper-toolkit
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Install Playwright browsers (for dynamic scraping)
playwright install chromium
```

### Run with Docker

```bash
docker compose run --rm scraper python examples/scrape_books.py
```

### Run an example

```bash
# Scrape books.toscrape.com → CSV
python examples/scrape_books.py

# Scrape a JS-rendered page → Excel
python examples/scrape_quotes_js.py
```

---

## Example Output

### Books scraper (`examples/scrape_books.py`)

```
Scraping page 1/50...
Scraping page 2/50...
...
✅ Scraped 1000 books → output/books.csv

Preview:
┌──────────────────────────────────────┬────────┬────────┐
│ Title                                │ Price  │ Rating │
├──────────────────────────────────────┼────────┼────────┤
│ A Light in the Attic                 │ £51.77 │ 3/5    │
│ Tipping the Velvet                   │ £53.74 │ 1/5    │
│ Soumission                           │ £50.10 │ 1/5    │
│ Sharp Objects                        │ £47.82 │ 4/5    │
│ ...                                  │ ...    │ ...    │
└──────────────────────────────────────┴────────┴────────┘
```

---

## Project Structure

```
web-scraper-toolkit/
├── scrapers/
│   ├── base.py             # Abstract base scraper
│   ├── static_scraper.py   # BeautifulSoup + httpx
│   └── dynamic_scraper.py  # Playwright (async)
├── exporters/
│   ├── csv_exporter.py     # Export to CSV
│   ├── excel_exporter.py   # Export to Excel (.xlsx)
│   └── json_exporter.py    # Export to JSON
├── examples/
│   ├── scrape_books.py     # Static: books.toscrape.com
│   ├── scrape_quotes_js.py # Dynamic: quotes.toscrape.com/js
│   └── scrape_jobs.py      # Static: job listings
├── output/                 # Scraped data output directory
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

---

## Usage

### Static scraping (BeautifulSoup)

```python
from scrapers.static_scraper import StaticScraper

scraper = StaticScraper(delay_range=(1.0, 3.0))

html = await scraper.fetch("https://example.com/products")
items = scraper.parse_all(html, "div.product", {
    "title": "h2::text",
    "price": "span.price::text",
    "url": "a::attr(href)",
})

scraper.to_csv(items, "output/products.csv")
```

### Dynamic scraping (Playwright)

```python
from scrapers.dynamic_scraper import DynamicScraper

async with DynamicScraper(headless=True) as scraper:
    page = await scraper.goto("https://example.com/spa")
    await scraper.scroll_to_bottom(page)
    items = await scraper.extract_all(page, "div.card", {
        "title": "h3",
        "desc": "p.description",
    })

scraper.to_excel(items, "output/results.xlsx")
```

---

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `PROXY_URL` | HTTP/SOCKS5 proxy | — |
| `MIN_DELAY` | Min delay between requests (seconds) | `1.0` |
| `MAX_DELAY` | Max delay between requests (seconds) | `3.0` |
| `MAX_RETRIES` | Retry count for failed requests | `3` |
| `USER_AGENT_ROTATE` | Rotate User-Agent headers | `true` |

---

## Tech Stack

- **Python 3.11+**
- **httpx** — async HTTP client
- **BeautifulSoup4** — HTML parsing
- **Playwright** — browser automation for JS-rendered pages
- **pandas** — data manipulation
- **openpyxl** — Excel export
- **Docker** — containerized execution

---

## License

MIT
