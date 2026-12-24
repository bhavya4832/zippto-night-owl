"""Bonus analysis: do night users also order more during the day?

Run from anywhere after notebook 02 has written data/processed/:

    venv\\Scripts\\python.exe bonus_day_orders.py

It writes reports/bonus_day_orders.md. It only reads the data.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent
LAUNCH = pd.Timestamp("2026-09-28")
BEFORE_START = LAUNCH - pd.Timedelta(weeks=8)  # 3 August
AFTER_END = LAUNCH + pd.Timedelta(weeks=8)     # 23 November, not included
RESAMPLES = 5000
SEED = 42

# ---------------------------------------------------------------------------
# Load: cleaned, delivered, non-test orders in the two 8-week windows
# ---------------------------------------------------------------------------
orders = pd.read_csv(
    ROOT / "data" / "processed" / "analysis_orders.csv",
    usecols=["customer_id", "status", "is_test", "created_at_ist"],
    parse_dates=["created_at_ist"],
)
users = pd.read_csv(ROOT / "data" / "raw" / "experiment_assignment.csv")
customers = pd.read_csv(ROOT / "data" / "raw" / "customers.csv", parse_dates=["signup_date"])

orders = orders[(orders["status"] == "DELIVERED") & (~orders["is_test"])]
orders = orders[(orders["created_at_ist"] >= BEFORE_START) & (orders["created_at_ist"] < AFTER_END)]
is_after = orders["created_at_ist"] >= LAUNCH
is_night = orders["created_at_ist"].dt.hour < 4

# Checks on the things this analysis relies on.
assert users["customer_id"].is_unique
assert orders["customer_id"].isin(users["customer_id"]).all()
assert (users["assigned_at"] == "2026-09-28").all()
assert customers["signup_date"].max() <= BEFORE_START  # everyone could order for all 8 weeks before
assert not (is_night & ~is_after).any()                # no night orders before launch


def count_per_user(mask):
    """Number of orders for every assigned user (0 if the user has none)."""
    counts = orders[mask].groupby("customer_id").size()
    return users["customer_id"].map(counts).fillna(0).astype(int)


users["day_before"] = count_per_user(~is_after & ~is_night)
users["day_after"] = count_per_user(is_after & ~is_night)
users["night_user"] = count_per_user(is_after & is_night) > 0
users["change"] = users["day_after"] - users["day_before"]

# ---------------------------------------------------------------------------
# 1. Day orders per user, night users and other users
# ---------------------------------------------------------------------------
night = users[users["night_user"]]
other = users[~users["night_user"]]
raw_gap = night["change"].mean() - other["change"].mean()


# ---------------------------------------------------------------------------
# 2. Same comparison, but only between users with the same day_before
# ---------------------------------------------------------------------------
def matched_difference(day_before, change, night_user):
    """Night minus other change inside each day_before group, then averaged.

    Each group counts as many times as it has night users.
    """
    size = day_before.max() + 1
    night_n = np.bincount(day_before[night_user], minlength=size)
    other_n = np.bincount(day_before[~night_user], minlength=size)
    night_sum = np.bincount(day_before[night_user], weights=change[night_user], minlength=size)
    other_sum = np.bincount(day_before[~night_user], weights=change[~night_user], minlength=size)
    both = (night_n > 0) & (other_n > 0)
    gaps = night_sum[both] / night_n[both] - other_sum[both] / other_n[both]
    return np.average(gaps, weights=night_n[both]), night_n[both].sum()


day_before = users["day_before"].to_numpy()
change = users["change"].to_numpy()
night_user = users["night_user"].to_numpy()
matched, matched_users = matched_difference(day_before, change, night_user)

# Bootstrap: draw users again with replacement many times and see how much the answer moves.
random = np.random.default_rng(SEED)
samples = []
for _ in range(RESAMPLES):
    picked = random.integers(0, len(users), len(users))
    samples.append(matched_difference(day_before[picked], change[picked], night_user[picked])[0])
matched_low, matched_high = np.percentile(samples, [2.5, 97.5])


# ---------------------------------------------------------------------------
# 3. Experiment: free delivery against control, all assigned users
# ---------------------------------------------------------------------------
def free_minus_control(column):
    """Means of both groups, the difference, its 95% interval and p-value (Welch t-test)."""
    free = users.loc[users["experiment_group"] == "free_delivery", column]
    control = users.loc[users["experiment_group"] == "control", column]
    test = stats.ttest_ind(free, control, equal_var=False)
    interval = test.confidence_interval(0.95)
    return {
        "free": free.mean(),
        "control": control.mean(),
        "difference": free.mean() - control.mean(),
        "low": interval.low,
        "high": interval.high,
        "p": test.pvalue,
    }


after = free_minus_control("day_after")
before = free_minus_control("day_before")
changed = free_minus_control("change")
night_share = users.groupby("experiment_group")["night_user"].mean() * 100


# ---------------------------------------------------------------------------
# Write the report
# ---------------------------------------------------------------------------
def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def signed(value, decimals=3):
    return f"{value:+.{decimals}f}"


part_1 = table(
    ["Users", "Number", "Day orders per user, 8 weeks before", "8 weeks after", "Change"],
    [
        [name, f"{len(group):,}", f"{group['day_before'].mean():.3f}",
         f"{group['day_after'].mean():.3f}", signed(group["change"].mean())]
        for name, group in [("Night users", night), ("Other users", other), ("All users", users)]
    ],
)

part_3 = table(
    ["Day orders per assigned user", "Free delivery", "Control", "Difference", "95% CI", "p-value"],
    [
        [name, f"{r['free']:.3f}", f"{r['control']:.3f}", signed(r["difference"]),
         f"{signed(r['low'])} to {signed(r['high'])}", f"{r['p']:.3f}"]
        for name, r in [("8 weeks after (main result)", after),
                        ("8 weeks before (balance check)", before),
                        ("Change, after minus before", changed)]
    ],
)


def verdict(low, high):
    if low > 0:
        return "an increase"
    if high < 0:
        return "a decrease"
    return "no clear change (the interval includes zero)"


report = f"""# Bonus: do night users also order more during the day?

Created by `bonus_day_orders.py`. Do not edit by hand.

## Definitions

- Orders: cleaned, delivered, non-test. Day order = 04:00 to 23:59 IST.
- Before = 3 August to 27 September 2026. After = 28 September to 22 November 2026 (8 weeks each).
- Night user = at least one delivered night order since launch. Everyone else is an "other user",
  including users with no orders at all.
- All {len(users):,} assigned users are counted. All signed up by 3 August.

## 1. Day orders per user (association only)

{part_1}

The unmatched change gap (night minus other) is {signed(raw_gap)} day orders per user over 8 weeks.

## 2. Matched on day orders before launch (association only)

Night users are compared with other users who had exactly the same number of day orders before
launch. The gaps are averaged, weighted by the number of night users at each level.

**Night users' change minus other users' change: {signed(matched)} day orders per user over 8 weeks
(95% CI {signed(matched_low)} to {signed(matched_high)}).**

{matched_users:,} of {len(night):,} night users have a match. The interval is a bootstrap
({RESAMPLES:,} resamples of users, seed {SEED}).

## 3. Experiment: effect of free night delivery on day orders (cause)

{part_3}

Free night delivery shows {verdict(after['low'], after['high'])} in day orders per user.
The share of users who became night users was {night_share['free_delivery']:.1f}% with free delivery
and {night_share['control']:.1f}% in control.
The top of the interval, {signed(after['high'])}, is {after['high'] / after['control'] * 100:.1f}% of the control average, so a much larger
increase is unlikely.

## What shows cause and what does not

| Result | Type | Why |
|---|---|---|
| 1. Night against other users | Association | Users chose whether to order at night. |
| 2. Matched comparison | Association | Matching removes differences in past day orders only, not the choice. |
| 3. Free delivery against control | Cause | Users were put in the groups by the experiment, not by their own behaviour. |

The result in part 3 is the effect of **free night delivery compared with a Rs 25 night fee**. It is
not the effect of having night delivery at all, because both groups had it. The balance check shows
how alike the groups were before launch. An earlier check (`reports/experiment.md`) found the groups
uneven on two other measures, so read the "change" row together with the main row.

## The bias from defining night users by later behaviour

"Night user" is decided by what a user did **after** launch, the same weeks in which the outcome is
measured.

- A user who stayed active after launch had more chances to place a night order. A user who stopped
  ordering cannot be a night user and falls into "other users". On its own, this would push the
  night users' day orders up compared with the others, even if night delivery changed nothing.
- Matching on day orders before launch does not fix this, because the selection happens afterwards.
  Two users with the same past can differ in how busy, or how interested in Zippto, they became.
- Other things can push the other way, for example if a night order replaces a day order. The size
  and even the direction of the total bias cannot be worked out from this data.
- So parts 1 and 2 cannot show whether night delivery changes how much people order in the day.
  A gap near zero does not prove there is no effect, because opposite effects can cancel out.
- There is no group without night delivery, so the effect of night delivery itself on day orders
  is not measured here.
"""

(ROOT / "reports" / "bonus_day_orders.md").write_text(report, encoding="utf-8")
print(report)
