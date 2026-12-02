"""Unit tests for feature engineering and late delivery calendar-day rule."""

import pandas as pd
from src.transform import build_order_summary


def test_same_day_delivery_not_flagged_late_at_midnight() -> None:
    cleaned = {
        "orders": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "customer_id": ["c1", "c2"],
            "order_status": ["delivered", "delivered"],
            "order_purchase_timestamp": pd.to_datetime(["2018-01-01 10:00:00", "2018-01-01 10:00:00"]),
            "order_approved_at": pd.to_datetime(["2018-01-01 10:30:00", "2018-01-01 10:30:00"]),
            "order_delivered_carrier_date": pd.to_datetime(["2018-01-02 12:00:00", "2018-01-02 12:00:00"]),
            "order_delivered_customer_date": pd.to_datetime(["2018-01-05 18:00:00", "2018-01-06 09:00:00"]),
            "order_estimated_delivery_date": pd.to_datetime(["2018-01-05 00:00:00", "2018-01-05 00:00:00"]),
        }),
        "order_items": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "order_item_id": [1, 1],
            "price": [100.0, 200.0],
            "freight_value": [15.0, 20.0],
        }),
        "order_payments": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "payment_value": [115.0, 220.0],
        }),
        "customers": pd.DataFrame({
            "customer_id": ["c1", "c2"],
            "customer_unique_id": ["u1", "u2"],
            "customer_state": ["SP", "RJ"],
            "customer_city": ["sao paulo", "rio de janeiro"],
        }),
    }

    summary = build_order_summary(cleaned)
    assert bool(summary.loc[summary["order_id"] == "o1", "is_late_delivery"].iloc[0]) is False
    assert bool(summary.loc[summary["order_id"] == "o2", "is_late_delivery"].iloc[0]) is True
