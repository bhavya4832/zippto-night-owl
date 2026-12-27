# Unit economics (M2)

Night delivery is not profitable under the current contribution-margin calculation. The average night order loses Rs 21.52, while the average day order contributes Rs 97.17. Before accounting for the night store cost, a night order contributes Rs 48.71. The average store handles about 33 night orders but needs about 47 to break even.

The delivery fee makes a meaningful difference. In an estimate where every user pays Rs 25, Bengaluru turns positive at Rs 7.64 per order, Mumbai nearly breaks even at Rs -1.11, while Gurugram and Hyderabad remain substantially loss-making. This is an estimate, not a measured experiment result.

![Margin](unit_economics_margin.png)

## Build-up (average Rs per order)

The average night basket is smaller than the day basket. Night orders also face a much higher rider cost. Before store costs, the night contribution is still positive, but the allocated store cost of Rs 70.23 per order pushes the overall margin below zero.

| Metric | Night | Day |
| --- | --- | --- |
| GMV | 475.08 | 575.30 |
| Discount | 10.84 | 11.73 |
| Goods margin | 102.13 | 123.99 |
| Delivery fee | 11.58 | 15.00 |
| Rider | 58.00 | 34.81 |
| Packaging | 7.00 | 7.00 |
| Before store | 48.71 | 97.17 |
| Store cost | 70.23 | 0.00 |
| Margin | -21.52 | 97.17 |

## Hour band and city

The city breakdown shows that the night loss is not evenly distributed. Bengaluru and Mumbai are relatively close to break-even, while Gurugram and Hyderabad absorb much higher store costs per order. The 06–22 and 22–24 bands are shown separately so their economics can be compared without treating them as part of the night window.

| Hour band / city | Orders | Before store | Store cost | Margin |
| --- | --- | --- | --- | --- |
| 1. 00–04 night / Bengaluru | 10,070 | 49.39 | 51.16 | -1.77 |
| 1. 00–04 night / Gurugram | 5,239 | 47.68 | 98.34 | -50.65 |
| 1. 00–04 night / Hyderabad | 5,061 | 49.65 | 101.80 | -52.14 |
| 1. 00–04 night / Mumbai | 8,973 | 48.01 | 57.42 | -9.41 |
| 2. 06–22 / Bengaluru | 43,722 | 97.91 | 0.00 | 97.91 |
| 2. 06–22 / Gurugram | 23,159 | 98.46 | 0.00 | 98.46 |
| 2. 06–22 / Hyderabad | 23,025 | 97.78 | 0.00 | 97.78 |
| 2. 06–22 / Mumbai | 39,821 | 97.91 | 0.00 | 97.91 |
| 3. 22–24 / Bengaluru | 4,957 | 88.85 | 0.00 | 88.85 |
| 3. 22–24 / Gurugram | 2,611 | 90.26 | 0.00 | 90.26 |
| 3. 22–24 / Hyderabad | 2,556 | 91.37 | 0.00 | 91.37 |
| 3. 22–24 / Mumbai | 4,532 | 90.41 | 0.00 | 90.41 |

## Break-even orders per store per night

Across all cities, stores average 32.70 orders per night but need 47.20 to break even under the constant-margin assumption. Bengaluru is closest to the required volume, while Gurugram and Hyderabad have the largest gaps.

| City | Before store | Orders now | Orders needed |
| --- | --- | --- | --- |
| Bengaluru | 49.40 | 45.00 | 46.60 |
| Gurugram | 47.70 | 23.40 | 48.20 |
| Hyderabad | 49.70 | 22.60 | 46.30 |
| Mumbai | 48.00 | 40.10 | 47.90 |
| All | 48.70 | 32.70 | 47.20 |

## Night margin by experiment group

The control group paid Rs 25 in delivery fees and had a less negative descriptive margin than the free-delivery group. The two allocation methods produce nearly identical group-level figures. These are order-level descriptive results, not the causal per-user experiment estimates.

| Group | Orders | Delivery fee | Before store | Margin city split | Margin store-night split |
| --- | --- | --- | --- | --- | --- |
| Control | 13,589 | 25.00 | 61.99 | -8.29 | -8.31 |
| Free delivery | 15,754 | 0.00 | 37.26 | -32.93 | -32.91 |

## Night margin by city and experiment group

The same pattern appears in each city: the control group has a higher margin per order than the free-delivery group. Bengaluru and Mumbai are positive in control, but negative under free delivery. Gurugram and Hyderabad remain negative in both groups.

| City | Control | Free delivery |
| --- | --- | --- |
| Bengaluru | 10.67 | -12.79 |
| Gurugram | -37.26 | -61.85 |
| Hyderabad | -38.52 | -64.49 |
| Mumbai | 4.52 | -20.95 |

## Estimate: every user pays the night fee

This scenario scales the control group to all users. It suggests an overall night margin of Rs -13.49 per order, better than the current reported margin but still negative. Bengaluru is estimated to turn positive, Mumbai is close to break-even, and the other two cities remain deeply negative. The scenario does not include confidence intervals.

| City | Orders | Before store | Store cost | Margin |
| --- | --- | --- | --- | --- |
| Bengaluru | 9,506 | 61.83 | 54.20 | 7.64 |
| Gurugram | 4,792 | 61.08 | 107.50 | -46.43 |
| Hyderabad | 4,835 | 63.28 | 106.57 | -43.29 |
| Mumbai | 8,172 | 61.93 | 63.04 | -1.11 |
| All | 27,305 | 61.99 | 75.47 | -13.49 |

This is descriptive. It is not the experiment result, which needs per-user effects and confidence intervals (M4).

## If refunds are also subtracted

The main margin does not deduct refunds. The following alternative views show how the reported margin changes under the two refund treatments. Under the refund-lost treatment, night margin falls from Rs -21.52 to Rs -24.36; the refund-cash-lost figure is more negative at Rs -34.44.

| Period | Margin | Margin on refund lost | Refund cash lost |
| --- | --- | --- | --- |
| Day | 97.17 | 94.88 | 86.76 |
| Night | -21.52 | -24.36 | -34.44 |

## Assumptions and limits

- Margin follows cost_sheet.json; refunds are not subtracted in the main figure.
- Night store cost is split across each city's night orders. The cost sheet specifies a store-night split; the final column of the group table shows that method.
- No day store cost is provided, so day and night are not a fully like-for-like comparison.
- Break-even assumes margin per order stays constant as volume increases.
- All values match v1.1; only the formatting of `orders.csv` differs.
