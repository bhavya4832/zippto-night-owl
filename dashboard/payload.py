"""Turn the order data into plain dictionaries that the page (ui/board.js) can draw.

All maths happens here, using metrics.py. The JavaScript only formats and draws.
"""

import json
from pathlib import Path

import pandas as pd

from metrics import compute_kpis, filter_orders, load_scenario, margin_buildup, summarize_by

EXPERIMENT_PATH = Path(__file__).resolve().parent / "experiment.json"

DEFAULT_FILTERS = {
    "since": True, "cities": [], "band": "all", "slots": [], "groups": [],
    "from_week": None, "to_week": None, "drill_city": None, "drill_store": None,
}


def records(table):
    """A table as a list of dictionaries with plain Python values."""
    return json.loads(table.to_json(orient="records"))


def fixed_payload(df):
    """Parts of the page that the filters never change: decision, habit and money."""
    launch = filter_orders(df, since_launch_only=True)
    night = launch[launch["hour_band"] == "night"]
    day = launch[launch["hour_band"] == "day"]
    scenario = load_scenario()

    cities = []
    for name, figures in scenario.items():
        cities.append({"name": name, "parts": margin_buildup(night[night["city"] == name]), **figures})

    # Margin per order for each hour of the day: all cities, then each city.
    hours = {}
    for name in ["All cities", *scenario]:
        rows = launch if name == "All cities" else launch[launch["city"] == name]
        by_hour = rows.groupby("hour")["margin"].agg(["mean", "size"])
        hours[name] = [{"hour": int(h), "margin": float(r["mean"]), "orders": int(r["size"])}
                       for h, r in by_hour.iterrows()]

    return {
        "cities": cities,
        "night": {"margin": compute_kpis(night)["margin_per_order"], "parts": margin_buildup(night)},
        "day": {"margin": compute_kpis(day)["margin_per_order"], "parts": margin_buildup(day)},
        "hours": hours,
        "experiment": json.loads(EXPERIMENT_PATH.read_text(encoding="utf-8")),
    }


def explore_payload(df, filters):
    """Figures for the Explore gate, for the filters chosen on the page."""
    since = filters["since"]
    week_source = df[df["since_launch"]] if since else df
    weeks = sorted(week_source["week_start"].astype(str).unique())
    first = filters["from_week"] if filters["from_week"] in weeks else weeks[0]
    last = filters["to_week"] if filters["to_week"] in weeks else weeks[-1]
    if first > last:
        first, last = last, first

    common = dict(
        since_launch_only=since,
        hour_bands=None if filters["band"] == "all" else [filters["band"]],
        time_slots=filters["slots"],
        weeks=[w for w in weeks if first <= w <= last],
        experiment_groups=filters["groups"],
    )
    rows = filter_orders(df, cities=filters["cities"], **common)
    result = {
        "weeks": weeks, "from_week": first, "to_week": last,
        "city_names": sorted(df["city"].cat.categories),
        "empty": rows.empty,
    }
    if rows.empty:
        return result

    night = rows[rows["hour_band"] == "night"]
    day = rows[rows["hour_band"] == "day"]
    result["kpis"] = {
        "all": compute_kpis(rows),
        "night": None if night.empty else compute_kpis(night),
        "day": None if day.empty else compute_kpis(day),
    }

    weekly = summarize_by(rows, ["week_start", "hour_band"])
    weekly["week_start"] = weekly["week_start"].astype(str)
    weekly["hour_band"] = weekly["hour_band"].astype(str)
    result["weekly"] = records(weekly[["week_start", "hour_band", "orders", "margin_per_order"]])

    groups = summarize_by(night, ["experiment_group"])
    groups["experiment_group"] = groups["experiment_group"].astype(str)
    result["groups"] = records(groups[["experiment_group", "orders", "margin_per_order"]])

    # Drill-down: all cities -> the stores of one city -> the hours of one store.
    level, table_rows, city, store = "city", rows, None, None
    if filters["drill_city"] in set(rows["city"].astype(str)):
        city = filters["drill_city"]
        level, table_rows = "store_id", rows[rows["city"] == city]
        if filters["drill_store"] in set(table_rows["store_id"].astype(str)):
            store = filters["drill_store"]
            level, table_rows = "hour", table_rows[table_rows["store_id"] == store]
    table = summarize_by(table_rows, [level]).sort_values(level)
    table[level] = table[level].astype(str)
    result["drill"] = {"city": city, "store": store,
                       "rows": records(table.rename(columns={level: "name"}))}
    return result
