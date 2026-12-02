"""Generate verified KPI summary and publication-ready EDA charts from cleaned/processed data."""

import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from src.config import CLEANED_DATA_DIR, PROCESSED_DATA_DIR, IMAGES_CHARTS_DIR, REPORTS_DIR
from src.utils import get_logger

logger = get_logger(__name__)
sns.set_theme(style="whitegrid", palette="deep")


def main() -> None:
    """Compute verified metrics and export 5 core EDA charts."""
    IMAGES_CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    orders = pd.read_csv(PROCESSED_DATA_DIR / "order_summary.csv", parse_dates=["order_purchase_timestamp"])
    rfm = pd.read_csv(PROCESSED_DATA_DIR / "customer_rfm.csv")
    items = pd.read_csv(CLEANED_DATA_DIR / "order_items_cleaned.csv")
    products = pd.read_csv(CLEANED_DATA_DIR / "products_cleaned.csv")
    payments = pd.read_csv(CLEANED_DATA_DIR / "order_payments_cleaned.csv")
    reviews = pd.read_csv(CLEANED_DATA_DIR / "order_reviews_cleaned.csv")

    delivered = orders[orders["order_status"] == "delivered"].copy()
    delivered_items = items.merge(delivered[["order_id"]], on="order_id", how="inner")

    # 1. Core Executive KPIs
    total_orders = int(orders["order_id"].nunique())
    delivered_orders = int(delivered["order_id"].nunique())
    canceled_orders = int((orders["order_status"] == "canceled").sum())
    unique_customers_delivered = int(delivered["customer_unique_id"].nunique())
    total_gmv = round(float(delivered_items["price"].sum()), 2)
    total_freight = round(float(delivered_items["freight_value"].sum()), 2)
    aov = round(total_gmv / delivered_orders, 2)
    freight_to_gmv_pct = round(total_freight * 100.0 / total_gmv, 2)
    repeat_customers = int(rfm["is_repeat_customer"].sum())
    repeat_rate_pct = round(repeat_customers * 100.0 / len(rfm), 2)

    # 2. Logistics & Review KPIs
    valid_del = delivered[delivered["is_late_delivery"].notna()].copy()
    late_rate_pct = round(float(valid_del["is_late_delivery"].astype(bool).mean() * 100.0), 2)
    ontime_rate_pct = round(100.0 - late_rate_pct, 2)
    avg_delivery_days = round(float(valid_del["total_delivery_days"].mean()), 2)
    median_delivery_days = round(float(valid_del["total_delivery_days"].median()), 2)

    rev_merged = valid_del[["order_id", "is_late_delivery"]].merge(
        reviews[["order_id", "review_score"]], on="order_id", how="inner"
    )
    ontime_scores = rev_merged[rev_merged["is_late_delivery"] == False]["review_score"]
    late_scores = rev_merged[rev_merged["is_late_delivery"] == True]["review_score"]
    _, p_val = stats.mannwhitneyu(ontime_scores, late_scores, alternative="two-sided")

    avg_review_all = round(float(reviews["review_score"].mean()), 2)
    avg_review_ontime = round(float(ontime_scores.mean()), 2)
    avg_review_late = round(float(late_scores.mean()), 2)
    neg_review_ontime_pct = round(float(ontime_scores.isin([1, 2]).mean() * 100.0), 2)
    neg_review_late_pct = round(float(late_scores.isin([1, 2]).mean() * 100.0), 2)

    # 3. Top Categories & Pareto
    cat_df = (
        delivered_items.merge(products[["product_id", "product_category_name_english"]], on="product_id", how="left")
        .groupby("product_category_name_english", as_index=False)["price"]
        .sum()
        .sort_values("price", ascending=False)
    )
    cat_df["cum_pct"] = cat_df["price"].cumsum() * 100.0 / cat_df["price"].sum()
    pareto_80_count = int((cat_df["cum_pct"] <= 80.0).sum()) + 1
    top3_cats = [
        {"category": row["product_category_name_english"], "gmv": round(float(row["price"]), 2)}
        for _, row in cat_df.head(3).iterrows()
    ]

    # 4. Payment summary
    pay_summary = (
        payments.groupby("payment_type", as_index=False)
        .agg(transactions=("order_id", "count"), total_value=("payment_value", "sum"))
        .sort_values("total_value", ascending=False)
    )
    total_payment_val = float(pay_summary["total_value"].sum())
    top_payment = pay_summary.iloc[0]

    # 5. State summary (min 100 delivered orders)
    state_del = (
        valid_del.groupby("customer_state", as_index=False)
        .agg(
            orders=("order_id", "count"),
            late_rate=("is_late_delivery", lambda s: s.astype(bool).mean() * 100.0),
            gmv=("order_merchandise_value", "sum"),
        )
    )
    state_top_gmv = state_del.sort_values("gmv", ascending=False).iloc[0]
    state_top_late = state_del[state_del["orders"] >= 100].sort_values("late_rate", ascending=False).iloc[0]

    # --- Charts ---
    # Chart 1: Monthly GMV & Delivered Orders
    monthly = (
        delivered.groupby("order_year_month", as_index=False)
        .agg(gmv=("order_merchandise_value", "sum"), orders=("order_id", "count"))
        .sort_values("order_year_month")
    )
    fig, ax1 = plt.subplots(figsize=(12, 5))
    ax1.bar(monthly["order_year_month"], monthly["gmv"] / 1e6, color="#1B365D", alpha=0.85, label="GMV (Million BRL)")
    ax1.set_ylabel("GMV (Million BRL)", color="#1B365D")
    ax1.set_title("Monthly GMV & Delivered Orders Trend (Olist 2016–2018)")
    ax1.tick_params(axis="x", rotation=45)
    ax2 = ax1.twinx()
    ax2.plot(monthly["order_year_month"], monthly["orders"], color="#E69F00", marker="o", linewidth=2, label="Delivered Orders")
    ax2.set_ylabel("Delivered Orders", color="#E69F00")
    fig.tight_layout()
    fig.savefig(IMAGES_CHARTS_DIR / "01_monthly_gmv_orders.png", dpi=150)
    plt.close(fig)

    # Chart 2: Top 10 Categories by GMV
    top10_cat = cat_df.head(10).sort_values("price", ascending=True)
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.barh(top10_cat["product_category_name_english"], top10_cat["price"] / 1e3, color="#2B6CB0")
    ax.set_title("Top 10 Product Categories by Delivered GMV")
    ax.set_xlabel("GMV (Thousand BRL)")
    fig.tight_layout()
    fig.savefig(IMAGES_CHARTS_DIR / "02_top10_categories_gmv.png", dpi=150)
    plt.close(fig)

    # Chart 3: RFM Frequency Distribution (1 vs 2+ orders)
    freq_counts = rfm["frequency"].clip(upper=4).value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar([str(k) if k < 4 else "4+" for k in freq_counts.index], freq_counts.values, color="#4A777A")
    ax.set_title("Customer Purchase Frequency Distribution (Unique Customers)")
    ax.set_xlabel("Number of Delivered Orders")
    ax.set_ylabel("Unique Customers")
    fig.tight_layout()
    fig.savefig(IMAGES_CHARTS_DIR / "03_customer_frequency.png", dpi=150)
    plt.close(fig)

    # Chart 4: Late Delivery Rate by State (Top 12 States >= 100 orders)
    top_late_states = state_del[state_del["orders"] >= 100].sort_values("late_rate", ascending=False).head(12).sort_values("late_rate")
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.barh(top_late_states["customer_state"], top_late_states["late_rate"], color="#D9534F")
    ax.set_title("Top 12 States with Highest Late Delivery Rate (>=100 Orders)")
    ax.set_xlabel("Late Delivery Rate (%)")
    fig.tight_layout()
    fig.savefig(IMAGES_CHARTS_DIR / "04_late_delivery_by_state.png", dpi=150)
    plt.close(fig)

    # Chart 5: Review Score On-time vs Late
    comp_df = pd.DataFrame({
        "Delivery Status": ["On-time", "Late"],
        "Avg Review Score": [avg_review_ontime, avg_review_late],
        "Negative Review %": [neg_review_ontime_pct, neg_review_late_pct],
    })
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
    axes[0].bar(comp_df["Delivery Status"], comp_df["Avg Review Score"], color=["#2E8B57", "#D9534F"])
    axes[0].set_ylim(0, 5.2)
    axes[0].set_title("Avg Review Score: On-time vs Late")
    axes[1].bar(comp_df["Delivery Status"], comp_df["Negative Review %"], color=["#2E8B57", "#D9534F"])
    axes[1].set_title("Negative Review Rate (1-2 Stars %)")
    fig.tight_layout()
    fig.savefig(IMAGES_CHARTS_DIR / "05_review_ontime_vs_late.png", dpi=150)
    plt.close(fig)

    metrics = {
        "total_orders": total_orders,
        "delivered_orders": delivered_orders,
        "canceled_orders": canceled_orders,
        "cancellation_rate_pct": round(canceled_orders * 100.0 / total_orders, 2),
        "unique_customers_delivered": unique_customers_delivered,
        "repeat_customers": repeat_customers,
        "repeat_purchase_rate_pct": repeat_rate_pct,
        "total_gmv_brl": total_gmv,
        "total_freight_brl": total_freight,
        "aov_brl": aov,
        "freight_to_gmv_pct": freight_to_gmv_pct,
        "avg_delivery_days": avg_delivery_days,
        "median_delivery_days": median_delivery_days,
        "late_delivery_rate_pct": late_rate_pct,
        "ontime_delivery_rate_pct": ontime_rate_pct,
        "avg_review_score_all": avg_review_all,
        "avg_review_ontime": avg_review_ontime,
        "avg_review_late": avg_review_late,
        "neg_review_ontime_pct": neg_review_ontime_pct,
        "neg_review_late_pct": neg_review_late_pct,
        "mann_whitney_p_value": float(p_val),
        "total_categories": int(len(cat_df)),
        "pareto_80_categories_count": pareto_80_count,
        "top3_categories": top3_cats,
        "top_payment_type": str(top_payment["payment_type"]),
        "top_payment_share_pct": round(float(top_payment["total_value"]) * 100.0 / total_payment_val, 2),
        "top_gmv_state": str(state_top_gmv["customer_state"]),
        "top_gmv_state_share_pct": round(float(state_top_gmv["gmv"]) * 100.0 / total_gmv, 2),
        "highest_late_state": str(state_top_late["customer_state"]),
        "highest_late_state_pct": round(float(state_top_late["late_rate"]), 2),
    }

    with open(REPORTS_DIR / "verified_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    logger.info("Generated 5 charts in %s and verified_metrics.json", IMAGES_CHARTS_DIR)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
