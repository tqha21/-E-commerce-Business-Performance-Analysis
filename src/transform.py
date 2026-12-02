"""Feature engineering module for Order, Logistics, Customer RFM, and Cohort tables."""

import pandas as pd
from src.config import PROCESSED_DATA_DIR
from src.utils import get_logger

logger = get_logger(__name__)


def build_order_summary(cleaned: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Build an order-grain analytical table with GMV, freight, and logistics metrics."""
    orders = cleaned["orders"].copy()
    items = cleaned["order_items"]
    payments = cleaned["order_payments"]
    customers = cleaned["customers"][["customer_id", "customer_unique_id", "customer_state", "customer_city"]]

    item_agg = (
        items.groupby("order_id", as_index=False)
        .agg(
            order_merchandise_value=("price", "sum"),
            order_freight_value=("freight_value", "sum"),
            order_item_count=("order_item_id", "count"),
        )
    )
    pay_agg = (
        payments.groupby("order_id", as_index=False)
        .agg(order_payment_value=("payment_value", "sum"))
    )

    df = (
        orders.merge(customers, on="customer_id", how="left")
        .merge(item_agg, on="order_id", how="left")
        .merge(pay_agg, on="order_id", how="left")
    )

    # Date features
    purchase_ts = df["order_purchase_timestamp"]
    df["order_date"] = purchase_ts.dt.date
    df["order_year"] = purchase_ts.dt.year
    df["order_month"] = purchase_ts.dt.month
    df["order_year_month"] = purchase_ts.dt.to_period("M").astype(str)
    df["order_quarter"] = purchase_ts.dt.quarter
    df["order_day_of_week"] = purchase_ts.dt.day_name()
    df["is_weekend"] = purchase_ts.dt.dayofweek.isin([5, 6])
    df["order_hour"] = purchase_ts.dt.hour

    # Logistics duration features (in days)
    df["approval_hours"] = (
        (df["order_approved_at"] - df["order_purchase_timestamp"]).dt.total_seconds() / 3600.0
    )
    df["carrier_handover_days"] = (
        (df["order_delivered_carrier_date"] - df["order_approved_at"]).dt.total_seconds() / 86400.0
    )
    df["transit_days"] = (
        (df["order_delivered_customer_date"] - df["order_delivered_carrier_date"]).dt.total_seconds() / 86400.0
    )
    df["total_delivery_days"] = (
        (df["order_delivered_customer_date"] - df["order_purchase_timestamp"]).dt.total_seconds() / 86400.0
    )

    # Calendar-day comparison avoids flagging same-day deliveries as late due to 00:00:00 estimates
    delivered_mask = (
        (df["order_status"] == "delivered")
        & df["order_delivered_customer_date"].notna()
        & df["order_estimated_delivery_date"].notna()
    )
    df["delivery_delay_days"] = pd.NA
    df["is_late_delivery"] = pd.NA

    delay_series = (
        df.loc[delivered_mask, "order_delivered_customer_date"].dt.normalize()
        - df.loc[delivered_mask, "order_estimated_delivery_date"].dt.normalize()
    ).dt.days

    df.loc[delivered_mask, "delivery_delay_days"] = delay_series
    df.loc[delivered_mask, "is_late_delivery"] = delay_series > 0
    return df


def build_customer_rfm(order_summary: pd.DataFrame) -> pd.DataFrame:
    """Compute RFM metrics per customer_unique_id for delivered orders."""
    delivered = order_summary[
        (order_summary["order_status"] == "delivered")
        & order_summary["customer_unique_id"].notna()
        & order_summary["order_merchandise_value"].notna()
    ].copy()

    if delivered.empty:
        return pd.DataFrame()

    reference_date = delivered["order_purchase_timestamp"].max().normalize() + pd.Timedelta(days=1)

    rfm = (
        delivered.groupby("customer_unique_id", as_index=False)
        .agg(
            first_purchase_date=("order_purchase_timestamp", "min"),
            last_purchase_date=("order_purchase_timestamp", "max"),
            frequency=("order_id", "nunique"),
            monetary=("order_merchandise_value", "sum"),
        )
    )
    rfm["recency_days"] = (reference_date - rfm["last_purchase_date"].dt.normalize()).dt.days
    rfm["avg_order_value"] = rfm["monetary"] / rfm["frequency"]
    rfm["is_repeat_customer"] = rfm["frequency"] >= 2
    return rfm


def run_transformations(
    cleaned: dict[str, pd.DataFrame],
    save_outputs: bool = True,
) -> dict[str, pd.DataFrame]:
    """Generate processed analytical datasets and optionally persist them to CSV."""
    order_summary = build_order_summary(cleaned)
    customer_rfm = build_customer_rfm(order_summary)

    processed = {
        "order_summary": order_summary,
        "customer_rfm": customer_rfm,
    }

    if save_outputs:
        PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
        for name, df in processed.items():
            df.to_csv(PROCESSED_DATA_DIR / f"{name}.csv", index=False)
        logger.info("Saved %d processed tables to %s", len(processed), PROCESSED_DATA_DIR)

    return processed
