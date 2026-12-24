"""Shared metric and aggregation helpers for the Zippto Night Owl dashboard."""

import json
from pathlib import Path

import pandas as pd

PARQUET_PATH = Path(__file__).resolve().parent / "orders_dashboard.parquet"


def load_orders(path: Path = PARQUET_PATH) -> pd.DataFrame:
    """Load the pre-built Parquet dataset."""
    return pd.read_parquet(path)


def filter_orders(
    df: pd.DataFrame,
    *,
    since_launch_only: bool = True,
    cities: list[str] | None = None,
    hour_bands: list[str] | None = None,
    time_slots: list[str] | None = None,
    weeks: list[str] | None = None,
    experiment_groups: list[str] | None = None,
) -> pd.DataFrame:
    """Filter orders according to the dashboard sidebar controls."""
    mask = pd.Series(True, index=df.index)
    if since_launch_only:
        mask &= df["since_launch"].astype(bool)
    if cities:
        mask &= df["city"].isin(cities)
    if hour_bands:
        mask &= df["hour_band"].isin(hour_bands)
    if time_slots:
        mask &= df["time_slot"].isin(time_slots)
    if weeks:
        mask &= df["week_start"].isin(weeks)
    if experiment_groups:
        mask &= df["experiment_group"].isin(experiment_groups)
    return df.loc[mask]


def compute_kpis(df: pd.DataFrame) -> dict[str, float]:
    """Compute top-level KPIs for any filtered order selection."""
    if df.empty:
        return {
            "orders": 0,
            "gmv": 0.0,
            "net_gmv": 0.0,
            "aov": 0.0,
            "margin_per_order": 0.0,
            "repeat_rate_pct": 0.0,
            "on_time_pct": 0.0,
        }

    orders_per_customer = df.groupby("customer_id", observed=True).size()
    repeat_rate_pct = float((orders_per_customer >= 2).mean() * 100.0)

    return {
        "orders": int(len(df)),
        "gmv": float(df["gmv"].sum()),
        "net_gmv": float(df["net_gmv"].sum()),
        "aov": float(df["gmv"].mean()),
        "margin_per_order": float(df["margin"].mean()),
        "repeat_rate_pct": repeat_rate_pct,
        "on_time_pct": float(df["on_time"].mean() * 100.0),
    }


def summarize_by(df: pd.DataFrame, group_cols: list[str]) -> pd.DataFrame:
    """Aggregate all dashboard metrics by one or more grouping columns."""
    if df.empty:
        return pd.DataFrame(
            columns=group_cols
            + [
                "orders",
                "gmv",
                "net_gmv",
                "aov",
                "margin_per_order",
                "on_time_pct",
                "repeat_rate_pct",
            ]
        )

    grouped = df.groupby(group_cols, observed=True, as_index=False).agg(
        orders=("order_id", "count"),
        gmv=("gmv", "sum"),
        net_gmv=("net_gmv", "sum"),
        aov=("gmv", "mean"),
        margin_per_order=("margin", "mean"),
        on_time_pct=("on_time", lambda s: float(s.mean() * 100.0)),
    )

    cust_counts = (
        df.groupby(group_cols + ["customer_id"], observed=True)
        .size()
        .reset_index(name="cust_orders")
    )
    cust_counts["is_repeat"] = cust_counts["cust_orders"] >= 2
    repeat_df = (
        cust_counts.groupby(group_cols, observed=True, as_index=False)["is_repeat"]
        .mean()
        .rename(columns={"is_repeat": "repeat_rate_pct"})
    )
    repeat_df["repeat_rate_pct"] = repeat_df["repeat_rate_pct"] * 100.0

    return grouped.merge(repeat_df, on=group_cols, how="left")


def margin_buildup(df: pd.DataFrame) -> dict[str, float]:
    """Average margin parts per order. Costs are negative, so the parts add up to margin."""
    return {
        "Goods margin": float(df["goods_margin"].mean()),
        "Delivery fee": float(df["delivery_fee"].mean()),
        "Rider": -float(df["rider_cost"].mean()),
        "Packaging": -float(df["packaging_cost"].mean()),
        "Store cost": -float(df["store_cost"].mean()),
        "Margin": float(df["margin"].mean()),
    }


def format_money(value: float) -> str:
    """Short rupee text: crore or lakh for large amounts."""
    sign = "-" if value < 0 else ""
    size = abs(value)
    if size >= 1_00_00_000:
        return f"{sign}₹{size / 1_00_00_000:,.2f} Cr"
    if size >= 1_00_000:
        return f"{sign}₹{size / 1_00_000:,.2f} L"
    return f"{sign}₹{size:,.0f}"


def format_rupees(value: float) -> str:
    """Rupees with two decimals, for per-order amounts."""
    sign = "-" if value < 0 else ""
    return f"{sign}₹{abs(value):,.2f}"


SCENARIO_PATH = Path(__file__).resolve().parent / "scenario_25.json"


def load_scenario(path: Path = SCENARIO_PATH) -> dict:
    """Today and Rs 25 plan figures per city, written by scenario_25.py."""
    return json.loads(path.read_text(encoding="utf-8"))["cities"]


def plan_totals(cities: dict, kept: list[str]) -> dict[str, float]:
    """Eight-week night totals. Cities that are not kept have zero under the plan."""
    today = sum(city["today_total"] for city in cities.values())
    plan = sum(cities[name]["plan_total"] for name in kept)
    return {"today": today, "plan": plan, "change": plan - today}


def format_rupees_exact(value: float) -> str:
    """Whole rupees with Indian commas, for example -₹6,31,513."""
    whole = round(value)
    sign = "-" if whole < 0 else ""
    digits = str(abs(whole))
    head, tail = digits[:-3], digits[-3:]
    groups = []
    while head:
        groups.insert(0, head[-2:])
        head = head[:-2]
    return f"{sign}₹{','.join(groups + [tail])}"
