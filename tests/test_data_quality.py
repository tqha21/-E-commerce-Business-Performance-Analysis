"""Unit tests for data quality validation rules."""

import pandas as pd
from src.validate import validate_cleaned_data


def _sample_tables() -> dict[str, pd.DataFrame]:
    return {
        "orders": pd.DataFrame({"order_id": ["o1", "o2"], "customer_id": ["c1", "c2"]}),
        "order_items": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "order_item_id": [1, 1],
            "product_id": ["p1", "p2"],
            "seller_id": ["s1", "s1"],
            "price": [100.0, 50.0],
        }),
        "customers": pd.DataFrame({"customer_id": ["c1", "c2"]}),
        "products": pd.DataFrame({"product_id": ["p1", "p2"]}),
        "sellers": pd.DataFrame({"seller_id": ["s1"]}),
        "order_reviews": pd.DataFrame({"review_score": [5, 1]}),
    }


def test_validation_passes_on_clean_sample() -> None:
    tables = _sample_tables()
    results = validate_cleaned_data(tables, tables, save_report=False)
    assert all(r.status == "PASS" for r in results)
