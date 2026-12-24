"""Estimate night margin per order if every user paid the Rs 25 night fee.

This is the "everyone pays Rs 25 at night" estimate used in reports/cfo_memo.md.
Run from the project root (notebook 02 must have written data/processed/ first):

    venv\\Scripts\\python.exe scenario_25.py

It writes reports/scenario_25.md, and dashboard/scenario_25.json for the dashboard.
"""

import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "dashboard"))
from metrics import filter_orders, load_orders  # noqa: E402

LAUNCH_DATE = "2026-09-28"
NIGHTS = 56
RIDER_COST = 58  # rider cost for every hour from 00:00 to 04:00
PACKAGING_COST = 7
STORE_COST_PER_NIGHT = 2300

# ---------------------------------------------------------------------------
# Load the data
# ---------------------------------------------------------------------------
orders = pd.read_csv(
    ROOT / "data" / "processed" / "analysis_orders.csv",
    usecols=["customer_id", "city", "status", "is_test", "gmv", "discount",
             "delivery_fee", "created_at_ist"],
    parse_dates=["created_at_ist"],
)
users = pd.read_csv(ROOT / "data" / "raw" / "experiment_assignment.csv")
customers = pd.read_csv(ROOT / "data" / "raw" / "customers.csv")
stores = pd.read_csv(ROOT / "data" / "raw" / "stores.csv")
rider_costs = pd.read_csv(ROOT / "data" / "raw" / "cost_rider_by_hour.csv")
cost_sheet = json.loads((ROOT / "data" / "raw" / "cost_sheet.json").read_text(encoding="utf-8"))

# Check that the fixed numbers above agree with the cost files.
night_rider_costs = rider_costs[rider_costs["hour"] < 4]["rider_cost_per_order"]
assert (night_rider_costs == RIDER_COST).all()
assert cost_sheet["packaging_cost_per_order"] == PACKAGING_COST
assert cost_sheet["night_store_cost_per_store_per_night_inr"] == STORE_COST_PER_NIGHT
goods_share = cost_sheet["gross_margin_on_goods"]  # 0.22

# Night orders: delivered, non-test, since launch, 00:00-04:00 IST.
night = orders[
    (orders["status"] == "DELIVERED")
    & (~orders["is_test"])
    & (orders["created_at_ist"] >= LAUNCH_DATE)
    & (orders["created_at_ist"].dt.hour < 4)
].copy()
night["margin_before_store"] = (
    goods_share * (night["gmv"] - night["discount"])
    + night["delivery_fee"]
    - RIDER_COST
    - PACKAGING_COST
)

# Give each night order its user's experiment group.
night = night.merge(users[["customer_id", "experiment_group"]], on="customer_id",
                    how="left", validate="many_to_one")
assert night["experiment_group"].notna().all()
control_night = night[night["experiment_group"] == "control"]
assert (control_night["delivery_fee"] == 25).all()

# Assigned users by city (all of them, also those who never ordered).
users = users.merge(customers[["customer_id", "city"]], on="customer_id",
                    how="left", validate="one_to_one")
assert users["city"].notna().all()


# ---------------------------------------------------------------------------
# The estimate
# ---------------------------------------------------------------------------
city_names = sorted(users["city"].unique())
# One overall ratio, used for every city: all assigned users / control users.
overall_ratio = len(users) / (users["experiment_group"] == "control").sum()


def estimate(cities, ratio=None):
    """Work out the estimate for one city, or for several cities pooled.

    ratio turns control orders into "everyone" orders. If it is not given,
    the cities' own all users / control users is used (the sensitivity check).
    """
    city_orders = control_night[control_night["city"].isin(cities)]
    city_users = users[users["city"].isin(cities)]
    all_users = len(city_users)
    control_users = int((city_users["experiment_group"] == "control").sum())
    night_stores = int((stores["city"].isin(cities) & stores["night_enabled"]).sum())

    average_margin = city_orders["margin_before_store"].mean()
    if ratio is None:
        ratio = all_users / control_users
    estimated_orders = len(city_orders) * ratio
    store_cost = night_stores * NIGHTS * STORE_COST_PER_NIGHT
    margin_per_order = average_margin - store_cost / estimated_orders
    return {
        "control_orders": len(city_orders),
        "all_users": all_users,
        "control_users": control_users,
        "ratio": ratio,
        "estimated_orders": estimated_orders,
        "average_margin": average_margin,
        "night_stores": night_stores,
        "store_cost": store_cost,
        "store_cost_per_order": store_cost / estimated_orders,
        "margin_per_order": margin_per_order,
        "total_margin": margin_per_order * estimated_orders,
    }


def all_results(ratio=None):
    """The estimate for each city, all cities, and Bengaluru + Mumbai."""
    results = {city: estimate([city], ratio) for city in city_names}
    results["All cities"] = estimate(city_names, ratio)

    # Bengaluru + Mumbai: add up the two city results, so each keeps its own figures.
    pair = [results["Bengaluru"], results["Mumbai"]]
    both = {key: pair[0][key] + pair[1][key]
            for key in ["control_orders", "all_users", "control_users", "estimated_orders",
                        "night_stores", "store_cost", "total_margin"]}
    both["ratio"] = both["estimated_orders"] / both["control_orders"]
    both["average_margin"] = (
        sum(r["average_margin"] * r["estimated_orders"] for r in pair) / both["estimated_orders"]
    )
    both["store_cost_per_order"] = both["store_cost"] / both["estimated_orders"]
    both["margin_per_order"] = both["total_margin"] / both["estimated_orders"]
    results["Bengaluru + Mumbai"] = both
    return results


results = all_results(overall_ratio)  # main result, the one in the memo
own_ratio_results = all_results()  # sensitivity check

# Both methods must lead to the same decision: the same places above or below zero.
for name in results:
    assert (results[name]["margin_per_order"] > 0) == (own_ratio_results[name]["margin_per_order"] > 0)

# ---------------------------------------------------------------------------
# The dashboard's control-group margins, for comparison
# ---------------------------------------------------------------------------
dashboard = filter_orders(load_orders(), since_launch_only=True, hour_bands=["night"],
                          experiment_groups=["control"])


def dashboard_figures(name):
    if name == "All cities":
        rows = dashboard
    elif name == "Bengaluru + Mumbai":
        rows = dashboard[dashboard["city"].isin(["Bengaluru", "Mumbai"])]
    else:
        rows = dashboard[dashboard["city"] == name]
    return {
        "orders": len(rows),
        "before_store": rows["margin_before_store"].mean(),
        "store_cost": rows["store_cost"].mean(),
        "margin": rows["margin"].mean(),
    }


# ---------------------------------------------------------------------------
# Write the report
# ---------------------------------------------------------------------------
def rupees(value, decimals=2):
    sign = "-" if value < 0 else "+"
    return f"{sign}Rs {abs(value):,.{decimals}f}"


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


working = table(
    ["City", "Control night orders", "Ratio used", "Estimated orders",
     "Average margin before store cost", "Night stores", "Store cost",
     "Store cost per order", "Margin per order", "Total margin"],
    [
        [
            name,
            f"{r['control_orders']:,}",
            f"{r['ratio']:.4f}",
            f"{r['estimated_orders']:,.1f}",
            f"Rs {r['average_margin']:,.2f}",
            f"{r['night_stores']}",
            f"Rs {r['store_cost']:,.0f}",
            f"Rs {r['store_cost_per_order']:,.2f}",
            rupees(r["margin_per_order"]),
            rupees(r["total_margin"], 0),
        ]
        for name, r in results.items()
    ],
)

comparison_rows = []
for name, r in results.items():
    d = dashboard_figures(name)
    # Both use the same control orders, so the margin before store cost must agree.
    assert d["orders"] == r["control_orders"]
    if name != "Bengaluru + Mumbai":
        assert abs(d["before_store"] - r["average_margin"]) < 0.001
    comparison_rows.append([
        name,
        f"Rs {d['store_cost']:,.2f}",
        rupees(d["margin"]),
        f"Rs {r['store_cost_per_order']:,.2f}",
        rupees(r["margin_per_order"]),
        rupees(r["margin_per_order"] - d["margin"]),
    ])
comparison = table(
    ["City", "Dashboard store cost per order", "Dashboard control margin",
     "Estimate store cost per order", "Estimate margin", "Difference"],
    comparison_rows,
)

sensitivity = table(
    ["City", "Own ratio", "Margin per order, one ratio", "Margin per order, own ratio",
     "Total margin, one ratio", "Total margin, own ratio"],
    [
        [
            name,
            f"{own['all_users'] / own['control_users']:.4f}",
            rupees(results[name]["margin_per_order"]),
            rupees(own["margin_per_order"]),
            rupees(results[name]["total_margin"], 0),
            rupees(own["total_margin"], 0),
        ]
        for name, own in own_ratio_results.items()
    ],
)

report = f"""# Estimate: everyone pays Rs 25 at night

Created by `scenario_25.py`. Do not edit by hand.

**This is an estimate, not a test result. It has no confidence interval.**
It assumes all assigned users would order like the control group, which paid Rs 25 at night.

## Method

- Night orders: cleaned, delivered, non-test orders since 28 September 2026, 00:00 to 04:00 IST.
- Margin before store cost = 22% x (GMV - discount) + delivery fee - Rs 58 rider - Rs 7 packaging.
- Average margin = the average of this over control-group night orders.
- Estimated orders = control night orders x all assigned users / control users.
  One overall ratio is used for every city: {len(users):,} / {(users['experiment_group'] == 'control').sum():,} = {overall_ratio:.4f}.
- Store cost = night stores x 56 nights x Rs 2,300.
- Margin per order = average margin - store cost / estimated orders.
- Total margin = margin per order x estimated orders.

Each city uses its own orders and the same overall ratio. "All cities" pools everything.
"Bengaluru + Mumbai" adds up the two city results.

## Working

{working}

## Sensitivity check: each city's own ratio

Here each city uses its own all users / control users instead of the overall ratio.

{sensitivity}

Both methods are reasonable and lead to the same decision: each place stays on the same side of
zero. Bengaluru is above break-even, Mumbai is slightly below, and Gurugram and Hyderabad are far
below. The main result uses one ratio, which matches `reports/cfo_memo.md`.

## Compared with the dashboard's control group

The dashboard figures come from `dashboard/metrics.py` (since launch, night, control group).

{comparison}

**Why they differ.** Both use the same control orders, so the margin before store cost is the same.
Only the store cost per order differs. The dashboard divides a city's store cost by the night orders
that really happened, in both groups together. The free delivery group ordered more often at night,
so there were more orders to share the cost. The estimate removes those extra orders: it asks how
many orders there would be if everyone behaved like the control group. Fewer orders share the same
store cost, so each order carries more of it and the margin is lower.

## Limits

- No confidence interval.
- Users who had free delivery may not behave like the control group once they are charged Rs 25.
- Closing a city may change daytime orders. This is not measured.
"""

(ROOT / "reports" / "scenario_25.md").write_text(report, encoding="utf-8")

# ---------------------------------------------------------------------------
# Small file for the dashboard's "Today vs Rs 25 plan" section
# ---------------------------------------------------------------------------
# "Today" is what really happened: every night order since launch, both groups.
today_night = filter_orders(load_orders(), since_launch_only=True, hour_bands=["night"])
plan_cities = {}
for city in city_names:
    rows = today_night[today_night["city"] == city]
    plan_cities[city] = {
        "today_orders": len(rows),
        "today_margin_per_order": float(rows["margin"].mean()),
        "today_total": float(rows["margin"].sum()),
        "plan_orders": float(results[city]["estimated_orders"]),
        "plan_margin_per_order": float(results[city]["margin_per_order"]),
        "plan_total": float(results[city]["total_margin"]),
    }
(ROOT / "dashboard" / "scenario_25.json").write_text(
    json.dumps({"created_by": "scenario_25.py", "cities": plan_cities}, indent=2) + "\n",
    encoding="utf-8",
)

for name, r in results.items():
    print(f"{name:20s} margin per order {r['margin_per_order']:8.2f}   "
          f"total {r['total_margin']:12,.0f}")
print("Wrote reports/scenario_25.md and dashboard/scenario_25.json")
