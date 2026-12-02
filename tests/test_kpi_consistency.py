"""Unit tests for KPI calculation consistency (GMV vs Freight vs AOV)."""

import pandas as pd
from src.transform import build_order_summary, build_customer_rfm


def test_gmv_excludes_canceled_and_separates_freight() -> None:
    cleaned = {
        "orders": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "customer_id": ["c1", "c2"],
            "order_status": ["delivered", "canceled"],
            "order_purchase_timestamp": pd.to_datetime(["2018-05-01 10:00:00", "2018-05-02 10:00:00"]),
            "order_approved_at": pd.to_datetime(["2018-05-01 11:00:00", "2018-05-02 11:00:00"]),
            "order_delivered_carrier_date": pd.to_datetime(["2018-05-02 10:00:00", pd.NaT]),
            "order_delivered_customer_date": pd.to_datetime(["2018-05-04 10:00:00", pd.NaT]),
            "order_estimated_delivery_date": pd.to_datetime(["2018-05-05 00:00:00", "2018-05-06 00:00:00"]),
        }),
        "order_items": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "order_item_id": [1, 1],
            "price": [150.0, 999.0],
            "freight_value": [20.0, 50.0],
        }),
        "order_payments": pd.DataFrame({
            "order_id": ["o1", "o2"],
            "payment_value": [170.0, 1049.0],
        }),
        "customers": pd.DataFrame({
            "customer_id": ["c1", "c2"],
            "customer_unique_id": ["u1", "u2"],
            "customer_state": ["SP", "MG"],
            "customer_city": ["sao paulo", "belo horizonte"],
        }),
    }

    summary = build_order_summary(cleaned)
    rfm = build_customer_rfm(summary)
    assert len(rfm) == 1
    assert float(rfm["monetary"].iloc[0]) == 150.0
