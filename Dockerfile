FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN playwright install --with-deps chromium

COPY . .

RUN useradd -m scraper
RUN mkdir -p /app/output && chown scraper:scraper /app/output
USER scraper

CMD ["python", "-m", "examples.scrape_books"]
