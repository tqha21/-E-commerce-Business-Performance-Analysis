"""Idempotent MySQL Loader: Staging -> Core Database."""

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine
from src.database import get_engine
from src.utils import get_logger

logger = get_logger(__name__)

# Strict dependency order for Core table loading (parents before children)
CORE_LOAD_ORDER = [
    ("category_translation", "category_translation"),
    ("customers", "customers"),
    ("sellers", "sellers"),
    ("products", "products"),
    ("orders", "orders"),
    ("order_items", "order_items"),
    ("order_payments", "order_payments"),
    ("order_reviews", "order_reviews"),
]


def load_to_mysql(cleaned: dict[str, pd.DataFrame], engine: Engine | None = None, chunksize: int = 5000) -> dict[str, int]:
    """Load cleaned DataFrames into MySQL staging and core tables idempotently."""
    engine = engine or get_engine()
    loaded_counts: dict[str, int] = {}

    # Step 1: Load Staging tables (safe to replace staging layer)
    for key, df in cleaned.items():
        stg_table = f"stg_{key}"
        df.to_sql(stg_table, con=engine, if_exists="replace", index=False, chunksize=chunksize, method="multi")
        logger.info("Loaded staging table %-28s | rows=%d", stg_table, len(df))

    # Step 2: Idempotent reload into Core tables (truncate in reverse FK order, insert in forward FK order)
    with engine.begin() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS = 0"))
        for _, core_table in reversed(CORE_LOAD_ORDER):
            conn.execute(text(f"TRUNCATE TABLE {core_table}"))
        conn.execute(text("SET FOREIGN_KEY_CHECKS = 1"))

    for key, core_table in CORE_LOAD_ORDER:
        df = cleaned[key].copy()
        # Keep only columns that match the Core schema
        if key == "products":
            cols = [
                "product_id", "product_category_name", "product_category_name_english",
                "product_name_lenght", "product_description_lenght", "product_photos_qty",
                "product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm",
            ]
            df = df[[c for c in cols if c in df.columns]]

        df.to_sql(core_table, con=engine, if_exists="append", index=False, chunksize=chunksize, method="multi")
        with engine.connect() as conn:
            db_count = int(conn.execute(text(f"SELECT COUNT(*) FROM {core_table}")).scalar() or 0)
        loaded_counts[core_table] = db_count
        if db_count != len(df):
            raise RuntimeError(f"Row count mismatch in {core_table}: expected {len(df)}, got {db_count}")
        logger.info("Verified core table %-24s | rows=%d", core_table, db_count)

    return loaded_counts
