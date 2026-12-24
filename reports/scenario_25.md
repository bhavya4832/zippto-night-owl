# Estimate: everyone pays Rs 25 at night

Created by `scenario_25.py`. Do not edit by hand.

**This is an estimate, not a test result. It has no confidence interval.**
It assumes all assigned users would order like the control group, which paid Rs 25 at night.

## Method

- Night orders: cleaned, delivered, non-test orders since 28 September 2026, 00:00 to 04:00 IST.
- Margin before store cost = 22% x (GMV - discount) + delivery fee - Rs 58 rider - Rs 7 packaging.
- Average margin = the average of this over control-group night orders.
- Estimated orders = control night orders x all assigned users / control users.
  One overall ratio is used for every city: 42,000 / 20,902 = 2.0094.
- Store cost = night stores x 56 nights x Rs 2,300.
- Margin per order = average margin - store cost / estimated orders.
- Total margin = margin per order x estimated orders.

Each city uses its own orders and the same overall ratio. "All cities" pools everything.
"Bengaluru + Mumbai" adds up the two city results.

## Working

| City | Control night orders | Ratio used | Estimated orders | Average margin before store cost | Night stores | Store cost | Store cost per order | Margin per order | Total margin |
|---|---|---|---|---|---|---|---|---|---|
| Bengaluru | 4,731 | 2.0094 | 9,506.4 | Rs 61.83 | 4 | Rs 515,200 | Rs 54.20 | +Rs 7.64 | +Rs 72,585 |
| Gurugram | 2,385 | 2.0094 | 4,792.4 | Rs 61.08 | 4 | Rs 515,200 | Rs 107.50 | -Rs 46.43 | -Rs 222,490 |
| Hyderabad | 2,406 | 2.0094 | 4,834.6 | Rs 63.28 | 4 | Rs 515,200 | Rs 106.57 | -Rs 43.29 | -Rs 209,280 |
| Mumbai | 4,067 | 2.0094 | 8,172.1 | Rs 61.93 | 4 | Rs 515,200 | Rs 63.04 | -Rs 1.11 | -Rs 9,080 |
| All cities | 13,589 | 2.0094 | 27,305.4 | Rs 61.99 | 16 | Rs 2,060,800 | Rs 75.47 | -Rs 13.49 | -Rs 368,266 |
| Bengaluru + Mumbai | 8,798 | 2.0094 | 17,678.5 | Rs 61.88 | 8 | Rs 1,030,400 | Rs 58.29 | +Rs 3.59 | +Rs 63,505 |

## Sensitivity check: each city's own ratio

Here each city uses its own all users / control users instead of the overall ratio.

| City | Own ratio | Margin per order, one ratio | Margin per order, own ratio | Total margin, one ratio | Total margin, own ratio |
|---|---|---|---|---|---|
| Bengaluru | 2.0191 | +Rs 7.64 | +Rs 7.90 | +Rs 72,585 | +Rs 75,430 |
| Gurugram | 1.9818 | -Rs 46.43 | -Rs 47.92 | -Rs 222,490 | -Rs 226,502 |
| Hyderabad | 1.9989 | -Rs 43.29 | -Rs 43.85 | -Rs 209,280 | -Rs 210,871 |
| Mumbai | 2.0213 | -Rs 1.11 | -Rs 0.74 | -Rs 9,080 | -Rs 6,086 |
| All cities | 2.0094 | -Rs 13.49 | -Rs 13.49 | -Rs 368,266 | -Rs 368,266 |
| Bengaluru + Mumbai | 2.0201 | +Rs 3.59 | +Rs 3.90 | +Rs 63,505 | +Rs 69,344 |

Both methods are reasonable and lead to the same decision: each place stays on the same side of
zero. Bengaluru is above break-even, Mumbai is slightly below, and Gurugram and Hyderabad are far
below. The main result uses one ratio, which matches `reports/cfo_memo.md`.

## Compared with the dashboard's control group

The dashboard figures come from `dashboard/metrics.py` (since launch, night, control group).

| City | Dashboard store cost per order | Dashboard control margin | Estimate store cost per order | Estimate margin | Difference |
|---|---|---|---|---|---|
| Bengaluru | Rs 51.16 | +Rs 10.67 | Rs 54.20 | +Rs 7.64 | -Rs 3.03 |
| Gurugram | Rs 98.34 | -Rs 37.26 | Rs 107.50 | -Rs 46.43 | -Rs 9.16 |
| Hyderabad | Rs 101.80 | -Rs 38.52 | Rs 106.57 | -Rs 43.29 | -Rs 4.77 |
| Mumbai | Rs 57.42 | +Rs 4.52 | Rs 63.04 | -Rs 1.11 | -Rs 5.63 |
| All cities | Rs 70.28 | -Rs 8.29 | Rs 75.47 | -Rs 13.49 | -Rs 5.19 |
| Bengaluru + Mumbai | Rs 54.05 | +Rs 7.82 | Rs 58.29 | +Rs 3.59 | -Rs 4.23 |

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
