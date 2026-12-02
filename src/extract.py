"""Extract raw Olist CSV files and generate a Data Inventory summary."""

from pathlib import Path
import pandas as pd
from src.config import RAW_DATA_DIR, RAW_FILES, REPORTS_DIR
from src.utils import get_logger

logger = get_logger(__name__)


def extract_raw_tables(raw_dir: Path = RAW_DATA_DIR) -> dict[str, pd.DataFrame]:
    """Read all 9 raw Olist CSV files and return a dictionary of DataFrames."""
    missing_files = [
        filename for filename in RAW_FILES.values() if not (raw_dir / filename).exists()
    ]
    if missing_files:
        raise FileNotFoundError(
            f"Missing raw CSV files in {raw_dir}: {', '.join(missing_files)}. "
            "Please download the Olist dataset from Kaggle and extract it into data/raw/."
        )

    datasets: dict[str, pd.DataFrame] = {}
    inventory_rows: list[dict] = []

    for table_name, filename in RAW_FILES.items():
        file_path = raw_dir / filename
        df = pd.read_csv(file_path, low_memory=False)
        datasets[table_name] = df

        file_size_mb = round(file_path.stat().st_size / (1024 * 1024), 2)
        inventory_rows.append(
            {
                "table_name": table_name,
                "file_name": filename,
                "file_size_mb": file_size_mb,
                "rows": len(df),
                "columns": df.shape[1],
            }
        )
        logger.info("Extracted %-22s | rows=%7d | cols=%2d | size=%.2f MB",
                    table_name, len(df), df.shape[1], file_size_mb)

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(inventory_rows).to_csv(REPORTS_DIR / "data_inventory.csv", index=False)
    return datasets
