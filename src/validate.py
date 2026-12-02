"""Data Quality & Integrity Validation Framework."""

from dataclasses import dataclass, asdict
import pandas as pd
from src.config import REPORTS_DIR
from src.utils import get_logger

logger = get_logger(__name__)


@dataclass
class ValidationResult:
    """Single validation rule execution result."""

    rule_id: str
    table: str
    rule_name: str
    expected: str
    actual: str
    failed_records: int
    severity: str
    status: str


def validate_cleaned_data(
    raw: dict[str, pd.DataFrame],
    cleaned: dict[str, pd.DataFrame],
    save_report: bool = True,
) -> list[ValidationResult]:
    """Run completeness, uniqueness, integrity, and monetary reconciliation checks."""
    results: list[ValidationResult] = []

    def add_check(
        rule_id: str,
        table: str,
        rule_name: str,
        expected: str,
        actual: str,
        failed_records: int,
        severity: str = "HIGH",
        warn_only: bool = False,
    ) -> None:
        if failed_records == 0:
            status = "PASS"
        elif warn_only:
            status = "WARNING"
        else:
            status = "FAIL"
        results.append(
            ValidationResult(rule_id, table, rule_name, expected, actual, failed_records, severity, status)
        )

    # 1. Primary Key / Composite Key Uniqueness
    orders_dup = int(cleaned["orders"]["order_id"].duplicated().sum())
    add_check("DQ-01", "orders", "Unique order_id", "0 duplicates", f"{orders_dup} duplicates", orders_dup)

    items_dup = int(cleaned["order_items"].duplicated(subset=["order_id", "order_item_id"]).sum())
    add_check("DQ-02", "order_items", "Unique (order_id, order_item_id)", "0 duplicates", f"{items_dup} duplicates", items_dup)

    cust_dup = int(cleaned["customers"]["customer_id"].duplicated().sum())
    add_check("DQ-03", "customers", "Unique customer_id", "0 duplicates", f"{cust_dup} duplicates", cust_dup)

    prod_dup = int(cleaned["products"]["product_id"].duplicated().sum())
    add_check("DQ-04", "products", "Unique product_id", "0 duplicates", f"{prod_dup} duplicates", prod_dup)

    seller_dup = int(cleaned["sellers"]["seller_id"].duplicated().sum())
    add_check("DQ-05", "sellers", "Unique seller_id", "0 duplicates", f"{seller_dup} duplicates", seller_dup)

    # 2. Referential Integrity
    orphan_orders_cust = int((~cleaned["orders"]["customer_id"].isin(cleaned["customers"]["customer_id"])).sum())
    add_check("DQ-06", "orders", "FK customer_id exists in customers", "0 orphans", f"{orphan_orders_cust} orphans", orphan_orders_cust)

    orphan_items_order = int((~cleaned["order_items"]["order_id"].isin(cleaned["orders"]["order_id"])).sum())
    add_check("DQ-07", "order_items", "FK order_id exists in orders", "0 orphans", f"{orphan_items_order} orphans", orphan_items_order)

    orphan_items_prod = int((~cleaned["order_items"]["product_id"].isin(cleaned["products"]["product_id"])).sum())
    add_check("DQ-08", "order_items", "FK product_id exists in products", "0 orphans", f"{orphan_items_prod} orphans", orphan_items_prod)

    orphan_items_seller = int((~cleaned["order_items"]["seller_id"].isin(cleaned["sellers"]["seller_id"])).sum())
    add_check("DQ-09", "order_items", "FK seller_id exists in sellers", "0 orphans", f"{orphan_items_seller} orphans", orphan_items_seller)

    # 3. Monetary Reconciliation (Raw vs Cleaned)
    raw_gmv = round(float(raw["order_items"]["price"].sum()), 2)
    clean_gmv = round(float(cleaned["order_items"]["price"].sum()), 2)
    diff_gmv = round(abs(raw_gmv - clean_gmv), 2)
    add_check(
        "DQ-10", "order_items", "Total price preservation (Raw vs Cleaned)",
        f"{raw_gmv:,.2f}", f"{clean_gmv:,.2f} (diff={diff_gmv})",
        0 if diff_gmv < 0.01 else 1, severity="MEDIUM", warn_only=True
    )

    # 4. Review Score Validity
    invalid_scores = int((~cleaned["order_reviews"]["review_score"].between(1, 5)).sum())
    add_check("DQ-11", "order_reviews", "Review score in [1, 5]", "0 invalid", f"{invalid_scores} invalid", invalid_scores)

    if save_report:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([asdict(r) for r in results]).to_csv(
            REPORTS_DIR / "data_quality_report.csv", index=False
        )
        logger.info("Saved data_quality_report.csv (%d checks)", len(results))

    return results
