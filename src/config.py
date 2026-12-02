"""Project configuration and directory paths."""

from pathlib import Path
import os
from dotenv import load_dotenv

# Base project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CLEANED_DATA_DIR = DATA_DIR / "cleaned"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REJECTED_DATA_DIR = DATA_DIR / "rejected"

# Output & logging directories
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"
IMAGES_CHARTS_DIR = BASE_DIR / "images" / "charts"

# Expected raw Olist CSV files
RAW_FILES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

# Database configuration (loaded from environment variables)
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "ecommerce_analytics")
DB_USER = os.getenv("DB_USER", "da_etl_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")


def ensure_directories() -> None:
    """Create required project directories if they do not exist."""
    for directory in [
        RAW_DATA_DIR,
        CLEANED_DATA_DIR,
        PROCESSED_DATA_DIR,
        REJECTED_DATA_DIR,
        LOGS_DIR,
        REPORTS_DIR,
        IMAGES_CHARTS_DIR,
    ]:
        directory.mkdir(parents=True, exist_ok=True)
