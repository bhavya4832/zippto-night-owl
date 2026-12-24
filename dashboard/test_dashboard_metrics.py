"""Tests verifying the dashboard Parquet dataset and metric calculations."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from metrics import (
    compute_kpis,
    filter_orders,
    format_money,
    format_rupees_exact,
    load_orders,
    load_scenario,
    margin_buildup,
    plan_totals,
)
from payload import DEFAULT_FILTERS, explore_payload


def test_all_16_weeks_delivered_orders():
    df = load_orders()
    assert df["week_start"].nunique() == 16
    kpis = compute_kpis(df)
    assert kpis["orders"] == 316_981


def test_since_launch_night_and_day_metrics():
    df = load_orders()

    night_df = filter_orders(df, since_launch_only=True, hour_bands=["night"])
    day_df = filter_orders(df, since_launch_only=True, hour_bands=["day"])

    night = compute_kpis(night_df)
    day = compute_kpis(day_df)

    assert night["orders"] == 29_343
    assert day["orders"] == 144_383

    assert round(night["aov"], 2) == 475.08
    assert round(day["aov"], 2) == 575.30

    assert round(night["on_time_pct"], 2) == 80.31
    assert round(day["on_time_pct"], 2) == 66.58

    assert round(night["margin_per_order"], 2) == -21.52
    assert round(day["margin_per_order"], 2) == 97.17

    assert round(night["repeat_rate_pct"], 2) == 85.72


def test_since_launch_night_margin_by_experiment_group():
    df = load_orders()

    ctrl_night = filter_orders(
        df,
        since_launch_only=True,
        hour_bands=["night"],
        experiment_groups=["control"],
    )
    free_night = filter_orders(
        df,
        since_launch_only=True,
        hour_bands=["night"],
        experiment_groups=["free_delivery"],
    )

    assert round(compute_kpis(ctrl_night)["margin_per_order"], 2) == -8.29
    assert round(compute_kpis(free_night)["margin_per_order"], 2) == -32.93


def test_margin_buildup_parts_add_up():
    df = load_orders()

    for band, margin in [("night", -21.52), ("day", 97.17)]:
        parts = margin_buildup(filter_orders(df, since_launch_only=True, hour_bands=[band]))
        total = parts.pop("Margin")

        assert round(total, 2) == margin
        assert round(sum(parts.values()), 2) == margin


def test_format_money_uses_crore_and_lakh():
    assert format_money(97_000_000) == "₹9.70 Cr"
    assert format_money(2_420_000) == "₹24.20 L"
    assert format_money(-850) == "-₹850"


def test_plan_totals_for_default_cities():
    totals = plan_totals(load_scenario(), ["Bengaluru", "Mumbai"])

    assert format_rupees_exact(totals["today"]) == "-₹6,31,513"
    assert format_rupees_exact(totals["plan"]) == "₹63,505"
    assert plan_totals(load_scenario(), [])["plan"] == 0



def test_experiment_figures_match_the_report():
    """experiment.json is typed from the report, so check every number is really there."""
    folder = Path(__file__).resolve().parent
    report = (folder.parent / "reports" / "experiment.md").read_text(encoding="utf-8")
    experiment = json.loads((folder / "experiment.json").read_text(encoding="utf-8"))
    for number, week in enumerate(experiment["weeks"], start=1):
        row = next(line for line in report.splitlines() if line.startswith(f"| week {number} "))
        cells = [cell.strip() for cell in row.split("|")]
        assert float(cells[2]) == week["free"]
        assert float(cells[3]) == week["control"]
        assert abs(float(cells[6].split()[0])) == week["lift"]
        assert f"({week['low']:+.1f} to {week['high']:+.1f})" in cells[6]
    for group in ("free", "control"):
        figures = experiment[group]
        assert f"{figures['night_orders_per_user']:.3f}" in report
        assert f"{figures['night_margin_per_user']:.2f}" in report
        assert f"{figures['total_margin_per_user']:.2f}" in report


def test_drill_down_reaches_hours():
    df = load_orders()
    stores = explore_payload(df, {**DEFAULT_FILTERS, "drill_city": "Mumbai"})["drill"]
    assert stores["city"] == "Mumbai"
    assert all(row["name"].startswith("SMUM") for row in stores["rows"])
    hours = explore_payload(df, {**DEFAULT_FILTERS, "drill_city": "Mumbai", "drill_store": "SMUM00"})["drill"]
    assert hours["store"] == "SMUM00"
    assert sum(row["orders"] for row in hours["rows"]) == stores["rows"][0]["orders"]
