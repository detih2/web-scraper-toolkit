"""Export scraped data to Excel (.xlsx) files."""

import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def export_excel(data: list[dict], filepath: str, sheet_name: str = "Data") -> None:
    """
    Write a list of dicts to an Excel file.

    Args:
        data: List of row dicts.
        filepath: Output .xlsx file path.
        sheet_name: Worksheet name.
    """
    if not data:
        logger.warning("No data to export")
        return

    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame(data)
    df.to_excel(path, index=False, sheet_name=sheet_name)

    logger.info("Exported %d rows to %s", len(data), filepath)
