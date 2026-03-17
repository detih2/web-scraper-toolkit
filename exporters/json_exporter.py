"""Export scraped data to JSON files."""

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def export_json(data: list[dict], filepath: str, indent: int = 2) -> None:
    """
    Write a list of dicts to a JSON file.

    Args:
        data: List of row dicts.
        filepath: Output .json file path.
        indent: JSON indentation level.
    """
    if not data:
        logger.warning("No data to export")
        return

    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)

    logger.info("Exported %d items to %s", len(data), filepath)
