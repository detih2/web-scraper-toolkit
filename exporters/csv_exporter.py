"""Export scraped data to CSV files."""

import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def export_csv(data: list[dict], filepath: str) -> None:
    """
    Write a list of dicts to a CSV file.

    Args:
        data: List of row dicts (all dicts should have the same keys).
        filepath: Output file path.
    """
    if not data:
        logger.warning("No data to export")
        return

    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(data[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    logger.info("Exported %d rows to %s", len(data), filepath)
