"""End-to-end ETL Pipeline Runner."""

import argparse
from src.config import ensure_directories
from src.extract import extract_raw_tables
from src.clean import clean_all_tables
from src.transform import run_transformations
from src.validate import validate_cleaned_data
from src.load import load_to_mysql
from src.utils import get_logger

logger = get_logger("run_pipeline")


def main(skip_db: bool = False) -> None:
    """Execute Extract -> Clean -> Transform -> Validate -> Load pipeline."""
    logger.info("Starting E-commerce ETL pipeline (skip_db=%s)", skip_db)
    ensure_directories()

    raw = extract_raw_tables()
    cleaned, _ = clean_all_tables(raw, save_outputs=True)
    run_transformations(cleaned, save_outputs=True)
    results = validate_cleaned_data(raw, cleaned, save_report=True)

    failed = [r for r in results if r.status == "FAIL"]
    if failed:
        for f in failed:
            logger.error("Validation FAIL [%s] %s: %s", f.rule_id, f.table, f.actual)
        raise RuntimeError(f"Pipeline halted due to {len(failed)} failed data quality checks.")

    if not skip_db:
        load_to_mysql(cleaned)
    else:
        logger.info("Skipped MySQL loading (--skip-db enabled).")

    logger.info("ETL pipeline completed successfully.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Olist E-commerce ETL Pipeline.")
    parser.add_argument("--skip-db", action="store_true", help="Skip MySQL load step.")
    args = parser.parse_args()
    main(skip_db=args.skip_db)
