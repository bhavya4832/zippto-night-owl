# Unit economics (M2)

**Answer: no, night orders are not margin-positive.** A night order loses Rs 21.52; a day order earns Rs 97.17.
Before the night store cost, a night order earns Rs 48.7. A store needs about 47 night orders a night to break even and gets 33.

**The delivery fee matters.** Estimated night margin if every user had paid Rs 25: Bengaluru 7.64, Mumbai -1.11, Gurugram -46.43, Hyderabad -43.29.

![Margin](unit_economics_margin.png)

## Build-up (average Rs per order)
| | night | day |
|---|---|---|
| gmv | 475.08 | 575.30 |
| discount | 10.84 | 11.73 |
| goods_margin | 102.13 | 123.99 |
| delivery_fee | 11.58 | 15.00 |
| rider | 58.00 | 34.81 |
| packaging | 7.00 | 7.00 |
| before_store | 48.71 | 97.17 |
| store_cost | 70.23 | 0.00 |
| margin | -21.52 | 97.17 |

## Hour band and city
| | orders | before_store | store_cost | margin |
|---|---|---|---|---|
| 1. 00-04 night / Bengaluru | 10,070 | 49.39 | 51.16 | -1.77 |
| 1. 00-04 night / Gurugram | 5,239 | 47.68 | 98.34 | -50.65 |
| 1. 00-04 night / Hyderabad | 5,061 | 49.65 | 101.80 | -52.14 |
| 1. 00-04 night / Mumbai | 8,973 | 48.01 | 57.42 | -9.41 |
| 2. 06-22 / Bengaluru | 43,722 | 97.91 | 0.00 | 97.91 |
| 2. 06-22 / Gurugram | 23,159 | 98.46 | 0.00 | 98.46 |
| 2. 06-22 / Hyderabad | 23,025 | 97.78 | 0.00 | 97.78 |
| 2. 06-22 / Mumbai | 39,821 | 97.91 | 0.00 | 97.91 |
| 3. 22-24 / Bengaluru | 4,957 | 88.85 | 0.00 | 88.85 |
| 3. 22-24 / Gurugram | 2,611 | 90.26 | 0.00 | 90.26 |
| 3. 22-24 / Hyderabad | 2,556 | 91.37 | 0.00 | 91.37 |
| 3. 22-24 / Mumbai | 4,532 | 90.41 | 0.00 | 90.41 |

## Break-even orders per store per night
| | before_store | orders_now | orders_needed |
|---|---|---|---|
| Bengaluru | 49.40 | 45.00 | 46.60 |
| Gurugram | 47.70 | 23.40 | 48.20 |
| Hyderabad | 49.70 | 22.60 | 46.30 |
| Mumbai | 48.00 | 40.10 | 47.90 |
| All | 48.70 | 32.70 | 47.20 |

## Night margin by experiment group
| | orders | delivery_fee | before_store | margin_city_split | margin_store_night_split |
|---|---|---|---|---|---|
| control | 13,589 | 25.00 | 61.99 | -8.29 | -8.31 |
| free_delivery | 15,754 | 0.00 | 37.26 | -32.93 | -32.91 |

## Night margin by city and experiment group
| | control | free_delivery |
|---|---|---|
| Bengaluru | 10.67 | -12.79 |
| Gurugram | -37.26 | -61.85 |
| Hyderabad | -38.52 | -64.49 |
| Mumbai | 4.52 | -20.95 |

## Estimate: every user pays the night fee
| | orders | before_store | store_cost | margin |
|---|---|---|---|---|
| Bengaluru | 9,506 | 61.83 | 54.20 | 7.64 |
| Gurugram | 4,792 | 61.08 | 107.50 | -46.43 |
| Hyderabad | 4,835 | 63.28 | 106.57 | -43.29 |
| Mumbai | 8,172 | 61.93 | 63.04 | -1.11 |
| All | 27,305 | 61.99 | 75.47 | -13.49 |

This scales the control group to all users. It is an estimate, without confidence intervals.

This is descriptive. It is not the experiment result, which needs per-user effects and confidence intervals (M4).

## If refunds are also subtracted
| | margin | margin_on_refund_lost | refund_cash_lost |
|---|---|---|---|
| day | 97.17 | 94.88 | 86.76 |
| night | -21.52 | -24.36 | -34.44 |

## Assumptions and limits
- Margin follows cost_sheet.json; refunds are not subtracted in the main figure.
- Night store cost is split across each city's night orders. The cost sheet says store-night; the last column of the group table shows that method.
- No day store cost is given, so day and night are not a full like-for-like comparison.
- Break-even assumes margin per order does not change as volume grows.
- Based on the v1 dataset. v1.1 has not been compared.
