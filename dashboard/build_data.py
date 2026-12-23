"""Build a compact Parquet file for the Streamlit dashboard.

Reads data/processed/analysis_orders.csv plus cost inputs from data/raw/
and writes dashboard/orders_dashboard.parquet with only the columns needed
by dashboard/app.py.
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PROCESSED_ORDERS = ROOT / "data" / "processed" / "analysis_orders.csv"
RIDER_COST_PATH = ROOT / "data" / "raw" / "cost_rider_by_hour.csv"
STORES_PATH = ROOT / "data" / "raw" / "stores.csv"
COST_SHEET_PATH = ROOT / "data" / "raw" / "cost_sheet.json"
OUTPUT_PARQUET = Path(__file__).resolve().parent / "orders_dashboard.parquet"

LAUNCH_DATE = pd.Timestamp("2026-09-28")


def assign_time_slot(hour: int) -> str:
    """Group 24 hours into 4 readable hour bands."""
    if 0 <= hour < 4:
        return "Night (00-03)"
    if 4 <= hour < 12:
        return "Morning (04-11)"
    if 12 <= hour < 18:
        return "Afternoon (12-17)"
    return "Evening (18-23)"


def build_dashboard_data() -> pd.DataFrame:
    """Load delivered non-test orders, compute unit economics, and save Parquet."""
    orders = pd.read_csv(
        PROCESSED_ORDERS,
        usecols=[
            "order_id",
            "customer_id",
            "store_id",
            "city",
            "status",
            "is_test",
            "gmv",
            "discount",
            "delivery_fee",
            "refund_amount",
            "experiment_group",
            "hour_band",
            "week_start",
            "since_launch",
            "on_time",
            "created_at_ist",
        ],
        parse_dates=["created_at_ist"],
    )

    # Keep delivered, non-test orders only.
    orders = orders[(orders["status"] == "DELIVERED") & (~orders["is_test"])].copy()

    rider_cost = pd.read_csv(RIDER_COST_PATH).set_index("hour")["rider_cost_per_order"]
    stores = pd.read_csv(STORES_PATH)
    with open(COST_SHEET_PATH, encoding="utf-8") as f:
        cost_sheet = json.load(f)

    orders["hour"] = orders["created_at_ist"].dt.hour.astype("int8")
    orders["time_slot"] = orders["hour"].map(assign_time_slot)
    orders["net_gmv"] = orders["gmv"] - orders["refund_amount"]

    # Unit economics matching notebooks/04_unit_economics.ipynb:
    # margin = 22% * (gmv - discount) + delivery_fee - rider_cost - packaging - night_store_cost
    orders["goods_margin"] = cost_sheet["gross_margin_on_goods"] * (
        orders["gmv"] - orders["discount"]
    )
    orders["rider_cost"] = orders["hour"].map(rider_cost)
    orders["packaging_cost"] = float(cost_sheet["packaging_cost_per_order"])
    orders["margin_before_store"] = (
        orders["goods_margin"]
        + orders["delivery_fee"]
        - orders["rider_cost"]
        - orders["packaging_cost"]
    )

    # Night store cost: 2,300 INR per night-enabled store per night since launch,
    # spread evenly across that city's night orders since launch.
    since_launch_mask = orders["since_launch"].astype(bool)
    max_launch_date = orders.loc[since_launch_mask, "created_at_ist"].max().normalize()
    number_of_nights = (max_launch_date - LAUNCH_DATE).days + 1
    night_cost_per_store = cost_sheet["night_store_cost_per_store_per_night_inr"]

    night_stores = stores[stores["night_enabled"]]
    city_night_cost = (
        night_stores.groupby("city").size() * number_of_nights * night_cost_per_store
    )
    night_since_launch = since_launch_mask & (orders["hour_band"] == "night")
    city_night_orders = orders.loc[night_since_launch].groupby("city").size()
    cost_per_night_order = city_night_cost / city_night_orders

    orders["store_cost"] = 0.0
    orders.loc[night_since_launch, "store_cost"] = orders.loc[
        night_since_launch, "city"
    ].map(cost_per_night_order)
    orders["margin"] = orders["margin_before_store"] - orders["store_cost"]

    keep_cols = [
        "order_id",
        "customer_id",
        "store_id",
        "city",
        "week_start",
        "since_launch",
        "hour_band",
        "time_slot",
        "hour",
        "experiment_group",
        "gmv",
        "net_gmv",
        "discount",
        "delivery_fee",
        "refund_amount",
        "on_time",
        "goods_margin",
        "rider_cost",
        "packaging_cost",
        "margin_before_store",
        "store_cost",
        "margin",
    ]
    result = orders[keep_cols].copy()

    # Compact string columns to keep the Parquet file small.
    for col in ["city", "week_start", "hour_band", "time_slot", "experiment_group", "store_id"]:
        result[col] = result[col].astype("category")

    result.to_parquet(OUTPUT_PARQUET, index=False)
    size_mb = OUTPUT_PARQUET.stat().st_size / (1024 * 1024)
    print(f"Wrote {len(result):,} rows to {OUTPUT_PARQUET} ({size_mb:.2f} MB)")
    return result


if __name__ == "__main__":
    build_dashboard_data()
