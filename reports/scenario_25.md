Estimate: What if everyone paid Rs 25 at night?
===============================================

This report estimates what would happen if all assigned users paid Rs 25 for night delivery. It uses the behavior of the control group as a proxy for everyone. It is a scenario estimate, not a new experiment result, and it does not have a confidence interval.

The main takeaway is that charging Rs 25 improves the picture, but it does not make every city profitable. Bengaluru is above break-even, Mumbai is just below it, and Gurugram and Hyderabad remain substantially loss-making. Across all four cities, the estimated loss is still about Rs 3.68 lakh over the 56-night period.

1. How the estimate was calculated
==================================

I started with cleaned, delivered, non-test night orders since 28 September 2026, between midnight and 4:00 AM IST. The script behind the estimate is scenario_25.py. The calculation follows these steps:

1. Calculate margin before store cost for each control-group order: 22% x (GMV - discount) + delivery fee - Rs 58 rider cost - Rs 7 packaging cost.

2. Take the average of that margin across the control group's night orders.

3. Scale up the control group's night orders to represent all 42,000 assigned users. The main estimate uses one common multiplier for every city: 42,000 / 20,902 = 2.0094.

4. Calculate fixed store cost as the number of night stores x 56 nights x Rs 2,300.

5. Divide store cost by estimated orders, then subtract it from the average margin before store cost.

6. Multiply the resulting margin per order by estimated orders to obtain total estimated margin.

Each city uses its own control orders and the same overall multiplier. All cities pools the city results, while Bengaluru + Mumbai combines those two cities.

2. Estimated results
====================

All figures below are scenario estimates.

| City | Control orders | Ratio | Est. orders | Before store / order | Stores | Store cost | Store / order | Margin / order | Total margin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bengaluru | 4,731 | 2.0094 | 9,506.4 | 61.83 | 4 | 515,200 | 54.20 | +7.64 | +72,585 |
| Gurugram | 2,385 | 2.0094 | 4,792.4 | 61.08 | 4 | 515,200 | 107.50 | -46.43 | -222,490 |
| Hyderabad | 2,406 | 2.0094 | 4,834.6 | 63.28 | 4 | 515,200 | 106.57 | -43.29 | -209,280 |
| Mumbai | 4,067 | 2.0094 | 8,172.1 | 61.93 | 4 | 515,200 | 63.04 | -1.11 | -9,080 |
| All cities | 13,589 | 2.0094 | 27,305.4 | 61.99 | 16 | 2,060,800 | 75.47 | -13.49 | -368,266 |
| Bengaluru + Mumbai | 8,798 | 2.0094 | 17,678.5 | 61.88 | 8 | 1,030,400 | 58.29 | +3.59 | +63,505 |

Amounts are in Rs. Estimated order counts can be fractional because they are modeled averages, not actual order counts.

Bengaluru generates an estimated Rs 7.64 per order after store cost. Mumbai remains slightly negative at Rs 1.11 per order. Gurugram and Hyderabad lose Rs 46.43 and Rs 43.29 per order respectively. Combining Bengaluru and Mumbai produces an estimated positive margin of Rs 3.59 per order, or Rs 63,505 in total. That combined result does not mean Mumbai is profitable on its own.

3. Sensitivity check: using each city's own multiplier
======================================================

The main model applies the same multiplier everywhere. To see whether that choice changes the conclusion, the script also uses each city's own ratio of assigned users to control users.

| City | Own ratio | Margin / order: common | Margin / order: own | Total: common | Total: own |
| --- | --- | --- | --- | --- | --- |
| Bengaluru | 2.0191 | +7.64 | +7.90 | +72,585 | +75,430 |
| Gurugram | 1.9818 | -46.43 | -47.92 | -222,490 | -226,502 |
| Hyderabad | 1.9989 | -43.29 | -43.85 | -209,280 | -210,871 |
| Mumbai | 2.0213 | -1.11 | -0.74 | -9,080 | -6,086 |
| All cities | 2.0094 | -13.49 | -13.49 | -368,266 | -368,266 |
| Bengaluru + Mumbai | 2.0201 | +3.59 | +3.90 | +63,505 | +69,344 |

Amounts are in Rs. The city-level conclusion does not change: Bengaluru remains positive, Mumbai remains slightly negative, and the other two cities remain well below zero. The combined Bengaluru + Mumbai estimate also stays positive. The main result uses the common ratio, consistent with the CFO memo.

4. Why this differs from the dashboard
======================================

The dashboard comparison uses the since-launch night control-group figures referenced from dashboard/metrics.py.

| City | Dashboard store / order | Dashboard margin | Estimate store / order | Estimate margin | Margin difference |
| --- | --- | --- | --- | --- | --- |
| Bengaluru | 51.16 | +10.67 | 54.20 | +7.64 | -3.03 |
| Gurugram | 98.34 | -37.26 | 107.50 | -46.43 | -9.16 |
| Hyderabad | 101.80 | -38.52 | 106.57 | -43.29 | -4.77 |
| Mumbai | 57.42 | +4.52 | 63.04 | -1.11 | -5.63 |
| All cities | 70.28 | -8.29 | 75.47 | -13.49 | -5.19 |
| Bengaluru + Mumbai | 54.05 | +7.82 | 58.29 | +3.59 | -4.23 |

Amounts are in Rs. The control orders and average margin before store cost are the same in both views. The difference comes from the denominator used to allocate store cost.

The dashboard spreads store cost across actual night orders from both experiment groups. The free-delivery group placed more orders, so the fixed cost was shared across a larger volume. The scenario instead assumes everyone orders like the paid control group. That produces fewer estimated orders to absorb the same store cost, increasing cost per order and reducing margin. This also explains why Mumbai changes from positive in the dashboard's control-group view to slightly negative in the all-pay estimate.

5. What this estimate cannot tell us
====================================

• No confidence interval is provided. The figures should not be presented as statistically established outcomes.

• Users who previously received free delivery may change their ordering behavior differently once they are charged Rs 25. The model assumes they behave like the control group.

• The estimate does not measure what happens to daytime orders if a city stops night delivery.

• The scenario does not establish whether a smaller fee would retain enough demand while improving economics. It models Rs 25, not alternative prices.

Bottom line: Rs 25 improves estimated unit economics, but the scenario still shows an overall loss. Bengaluru is the strongest city; Mumbai is close to break-even but remains negative under the main estimate. The two-city positive total should not be mistaken for proof that both cities are profitable.
