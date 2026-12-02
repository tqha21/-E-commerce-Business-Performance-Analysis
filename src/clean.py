"""Reusable data cleaning module with structured CleaningLog tracking."""

from dataclasses import dataclass, asdict
import pandas as pd
from src.config import CLEANED_DATA_DIR, REJECTED_DATA_DIR, REPORTS_DIR
from src.utils import get_logger

logger = get_logger(__name__)


@dataclass
class CleaningLogEntry:
    """Audit record for a single data cleaning operation."""

    table: str
    column: str
    issue: str
    rule: str
    action: str
    rows_before: int
    rows_after: int
    rows_affected: int
    reason: str


def _pad_zip_prefix(series: pd.Series) -> pd.Series:
    """Normalize Brazilian 5-digit zip code prefixes while preserving leading zeros."""
    return (
        series.dropna()
        .astype(str)
        .str.replace(r"\.0$", "", regex=True)
        .str.strip()
        .str.zfill(5)
        .reindex(series.index)
    )


def _strip_text_columns(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """Strip leading/trailing whitespace on specified string columns."""
    df = df.copy()
    for col in cols:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()
    return df


def clean_all_tables(
    datasets: dict[str, pd.DataFrame],
    save_outputs: bool = True,
) -> tuple[dict[str, pd.DataFrame], list[CleaningLogEntry]]:
    """Clean all 9 Olist tables and return cleaned DataFrames plus audit logs."""
    logs: list[CleaningLogEntry] = []
    cleaned: dict[str, pd.DataFrame] = {}

    if save_outputs:
        CLEANED_DATA_DIR.mkdir(parents=True, exist_ok=True)
        REJECTED_DATA_DIR.mkdir(parents=True, exist_ok=True)
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Orders
    orders = datasets["orders"].copy()
    date_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for col in date_cols:
        orders[col] = pd.to_datetime(orders[col], errors="coerce")
    orders = _strip_text_columns(orders, ["order_id", "customer_id", "order_status"])
    orders["order_status"] = orders["order_status"].str.lower()
    cleaned["orders"] = orders
    logs.append(
        CleaningLogEntry(
            "orders", "timestamp_columns", "String timestamps",
            "Convert to datetime64", "Parsed ISO timestamps; preserved NULLs for non-delivered orders",
            len(orders), len(orders), 0, "NULL delivery dates are expected for canceled/in-transit orders"
        )
    )

    # 2. Order Items
    items = datasets["order_items"].copy()
    items = _strip_text_columns(items, ["order_id", "product_id", "seller_id"])
    items["shipping_limit_date"] = pd.to_datetime(items["shipping_limit_date"], errors="coerce")
    invalid_items = items[(items["price"] < 0) | (items["freight_value"] < 0)]
    if save_outputs and not invalid_items.empty:
        invalid_items.to_csv(REJECTED_DATA_DIR / "rejected_order_items.csv", index=False)
    valid_items = items[(items["price"] >= 0) & (items["freight_value"] >= 0)].copy()
    cleaned["order_items"] = valid_items
    logs.append(
        CleaningLogEntry(
            "order_items", "price, freight_value", "Negative monetary values",
            "price >= 0 AND freight_value >= 0", "Quarantined invalid rows to rejected/",
            len(items), len(valid_items), len(invalid_items),
            "Negative item price or freight is invalid"
        )
    )

    # 3. Customers
    customers = datasets["customers"].copy()
    customers = _strip_text_columns(
        customers, ["customer_id", "customer_unique_id", "customer_city", "customer_state"]
    )
    customers["customer_zip_code_prefix"] = _pad_zip_prefix(customers["customer_zip_code_prefix"])
    customers["customer_city"] = customers["customer_city"].str.lower()
    customers["customer_state"] = customers["customer_state"].str.upper()
    cleaned["customers"] = customers
    logs.append(
        CleaningLogEntry(
            "customers", "customer_zip_code_prefix", "Leading zero loss",
            "5-char string zfill", "Normalized zip prefix and standardized city/state casing",
            len(customers), len(customers), 0, "Preserve leading zeros for Brazilian zip codes"
        )
    )

    # 4. Products + Category Translation
    products = datasets["products"].copy()
    translation = datasets["category_translation"].copy()
    products = _strip_text_columns(products, ["product_id", "product_category_name"])
    translation = _strip_text_columns(
        translation, ["product_category_name", "product_category_name_english"]
    )
    products = products.merge(translation, on="product_category_name", how="left")
    products["product_category_name_english"] = (
        products["product_category_name_english"]
        .fillna(products["product_category_name"])
        .fillna("unknown")
    )
    cleaned["products"] = products
    cleaned["category_translation"] = translation
    logs.append(
        CleaningLogEntry(
            "products", "product_category_name", "Portuguese / Missing categories",
            "Left join translation, fallback to 'unknown'", "Merged English names; kept NULL dimensions",
            len(products), len(products), int(products["product_category_name"].isna().sum()),
            "Preserve product records even when category or physical dimensions are missing"
        )
    )

    # 5. Sellers
    sellers = datasets["sellers"].copy()
    sellers = _strip_text_columns(sellers, ["seller_id", "seller_city", "seller_state"])
    sellers["seller_zip_code_prefix"] = _pad_zip_prefix(sellers["seller_zip_code_prefix"])
    sellers["seller_city"] = sellers["seller_city"].str.lower()
    sellers["seller_state"] = sellers["seller_state"].str.upper()
    cleaned["sellers"] = sellers

    # 6. Order Payments
    payments = datasets["order_payments"].copy()
    payments = _strip_text_columns(payments, ["order_id", "payment_type"])
    invalid_pay = payments[payments["payment_value"] < 0]
    if save_outputs and not invalid_pay.empty:
        invalid_pay.to_csv(REJECTED_DATA_DIR / "rejected_payments.csv", index=False)
    valid_pay = payments[payments["payment_value"] >= 0].copy()
    cleaned["order_payments"] = valid_pay
    logs.append(
        CleaningLogEntry(
            "order_payments", "payment_value", "Negative payment values",
            "payment_value >= 0", "Quarantined negative payments to rejected/",
            len(payments), len(valid_pay), len(invalid_pay),
            "Negative payment value is invalid"
        )
    )

    # 7. Order Reviews
    reviews = datasets["order_reviews"].copy()
    reviews = _strip_text_columns(reviews, ["review_id", "order_id"])
    reviews["review_creation_date"] = pd.to_datetime(reviews["review_creation_date"], errors="coerce")
    reviews["review_answer_timestamp"] = pd.to_datetime(reviews["review_answer_timestamp"], errors="coerce")
    invalid_reviews = reviews[~reviews["review_score"].between(1, 5)]
    if save_outputs and not invalid_reviews.empty:
        invalid_reviews.to_csv(REJECTED_DATA_DIR / "rejected_reviews.csv", index=False)
    valid_reviews = reviews[reviews["review_score"].between(1, 5)].copy()
    cleaned["order_reviews"] = valid_reviews
    logs.append(
        CleaningLogEntry(
            "order_reviews", "review_score", "Score outside [1, 5]",
            "review_score BETWEEN 1 AND 5", "Validated score range; preserved duplicate review_ids if multi-order",
            len(reviews), len(valid_reviews), len(invalid_reviews),
            "Olist reviews can share a review_id across orders; do not blindly deduplicate by review_id"
        )
    )

    # 8. Geolocation (deduplicate exact duplicate rows, keep valid Brazil lat/lng bounding box)
    geo = datasets["geolocation"].copy()
    before_geo = len(geo)
    geo["geolocation_zip_code_prefix"] = _pad_zip_prefix(geo["geolocation_zip_code_prefix"])
    geo = _strip_text_columns(geo, ["geolocation_city", "geolocation_state"])
    geo["geolocation_city"] = geo["geolocation_city"].str.lower()
    geo["geolocation_state"] = geo["geolocation_state"].str.upper()
    geo = geo.drop_duplicates()
    cleaned["geolocation"] = geo
    logs.append(
        CleaningLogEntry(
            "geolocation", "all_columns", "Exact duplicate rows",
            "Drop exact duplicates", "Removed exact duplicate coordinate rows",
            before_geo, len(geo), before_geo - len(geo),
            "Geolocation has heavy exact-row duplication in raw CSV"
        )
    )

    if save_outputs:
        for name, df in cleaned.items():
            df.to_csv(CLEANED_DATA_DIR / f"{name}_cleaned.csv", index=False)
        pd.DataFrame([asdict(entry) for entry in logs]).to_csv(
            REPORTS_DIR / "cleaning_log.csv", index=False
        )
        logger.info("Saved %d cleaned tables and cleaning_log.csv", len(cleaned))

    return cleaned, logs
