"""Tests verifying the dashboard Parquet dataset and metric calculations."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from metrics import compute_kpis, filter_orders, load_orders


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
