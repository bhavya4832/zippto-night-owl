# Experiment readout (M4): free night delivery vs control

## Main takeaway
Free night delivery increased night orders, but the effect weakened over time. The extra orders did not earn enough to cover the delivery fee waived on all night orders.

- Night orders per assigned user: 0.747 with free delivery versus 0.650 in control, a 14.9% lift (95% CI: 10.1% to 19.9%; p <0.001).
- Night conversion increased by only 0.35 percentage points (CI: -0.41 to +1.14; p = 0.382). The lift therefore appears to come mainly from existing night buyers ordering more often, rather than a substantial increase in the number of night buyers. This is an inference, not a direct buyer-segment breakdown.
- Night margin per assigned user fell by Rs 12.48 (CI: -14.17 to -10.83), before fixed store costs. Roughly, extra orders contributed Rs 3.6 per user, while waiving the Rs 25 fee on orders that would have happened anyway cost Rs 16.3 per user.
- There is no evidence of a shift away from daytime orders: day orders increased by 0.033 per user (CI: -0.028 to +0.090). Total orders increased by 0.129 per user, but total margin fell by Rs 7.47 (CI: -13.77 to -1.20; p = 0.023).
- Weekly lift fell from about 37% in week 1 to effectively zero in week 8 (CI: -7% to +7%). The eight-week average should not be treated as the expected long-term lift.

Setup: All 42,000 assigned users were included, including users with no orders. The analysis covers delivered orders since 28 September 2026, over eight full weeks. Tests are at the user level: 95% confidence intervals use 2,000 bootstrap resamples of users; p-values use 2,000 permutations of group labels; seed 42. The reported minimum p-value resolution is 0.0005, shown as <0.001.

## 1. Was the split random?
Group sizes were close: 21,098 free delivery and 20,902 control. The free share was 0.5023 (p = 0.341 against a 50/50 split), so there is no evidence of a group-size imbalance.

### Before launch
The groups were similar in orders per user, AOV and city mix. However, the free group had a slightly higher share of prior buyers and a lower average number of days since signup at launch.

| Metric | Free delivery | Control | Difference | 95% CI | p-value |
|---|---:|---:|---:|---|---:|
| Orders per user | 3.4076 | 3.4141 | -0.0065 | -0.0661 to +0.0504 | 0.820 |
| Share who ordered | 0.8682 | 0.8577 | +0.0105 | +0.0037 to +0.0170 | 0.003 |
| AOV (Rs) | 575.71 | 577.87 | -2.16 | -4.99 to +0.75 | 0.136 |
| Days since signup | 253.6172 | 256.5688 | -2.9516 | -5.2182 to -0.7569 | 0.013 |

### City mix (% of group; chi-square p = 0.492)
| City | Control | Free delivery |
|---|---:|---:|
| Bengaluru | 34.06 | 34.39 |
| Gurugram | 18.17 | 17.67 |
| Hyderabad | 17.85 | 17.67 |
| Mumbai | 29.92 | 30.27 |

Two checks were uneven: prior buyer share (86.8% versus 85.8%, p = 0.003) and signup age (p = 0.013). With five checks, one nominally significant result can occur by chance; two warrant closer inspection. After adjusting for pre-launch orders, prior buyer status, signup age and city, the conclusions remained similar.

### Adjusted results
| Metric | Difference | 95% CI | p-value |
|---|---:|---|---:|
| Night orders/user | +0.0969 | +0.0673 to +0.1266 | <0.001 |
| Night margin/user (Rs) | -12.4928 | -14.1722 to -10.8135 | <0.001 |
| Total margin/user (Rs) | -7.1217 | -12.2973 to -1.9461 | 0.007 |

The observed imbalances do not appear to explain the main results, although unmeasured differences remain possible.

## 2. Effect since launch: night orders (free minus control)
Margin = 22% × (GMV − discount) + delivery fee − rider cost by hour − Rs 7 packaging, excluding fixed night store cost.

| Metric | Free | Control | Difference | 95% CI | Lift % (95% CI) | p |
|---|---:|---:|---:|---|---|---:|
| Night conversion | 0.2153 | 0.2118 | +0.0035 | -0.0041 to +0.0114 | +1.7 (-1.9 to +5.5) | 0.382 |
| Night orders/user | 0.7467 | 0.6501 | +0.0966 | +0.0668 to +0.1264 | +14.9 (+10.1 to +19.9) | <0.001 |
| Night AOV (Rs) | 475.54 | 474.54 | +0.99 | -4.04 to +6.28 | +0.2 (-0.8 to +1.3) | 0.711 |
| Night margin/user (Rs) | 27.82 | 40.30 | -12.48 | -14.17 to -10.83 | -31.0 (-34.2 to -27.5) | <0.001 |
| Night margin/order (Rs) | 37.26 | 61.99 | -24.73 | -25.81 to -23.57 | -39.9 (-41.4 to -38.4) | <0.001 |

AOV was essentially unchanged. Conversion moved only slightly, and its interval includes no change. This supports the interpretation that existing night buyers ordered more often. Each extra free order still contributed about Rs 37 before store costs, but removing the Rs 25 fee reduced margin across all night orders.

## 3. Did night orders only move from the day?
| Metric | Free | Control | Difference | 95% CI | Lift % (95% CI) | p |
|---|---:|---:|---:|---|---|---:|
| Day orders/user | 3.4539 | 3.4213 | +0.0326 | -0.0285 to +0.0897 | +1.0 (-0.8 to +2.6) | 0.273 |
| Day conversion | 0.8657 | 0.8653 | +0.0004 | -0.0064 to +0.0067 | +0.0 (-0.7 to +0.8) | 0.900 |
| Day margin/user (Rs) | 336.55 | 331.54 | +5.01 | -1.21 to +11.01 | +1.5 (-0.4 to +3.3) | 0.104 |
| Total orders/user | 4.2006 | 4.0714 | +0.1292 | +0.0618 to +0.1926 | +3.2 (+1.5 to +4.8) | <0.001 |
| Total margin/user (Rs) | 364.37 | 371.84 | -7.47 | -13.77 to -1.20 | -2.0 (-3.7 to -0.3) | 0.023 |

Day orders and conversion did not fall in a statistically clear way. There is no evidence of daytime cannibalization. Total orders increased, but total margin fell, consistent with waiving the fee on orders that would have occurred anyway.

## 4. Novelty: lift by week since launch
| Week | Free | Control | Difference | 95% CI | Lift % (95% CI) | p |
|---|---:|---:|---:|---|---|---:|
| week 1 | 0.1084 | 0.0794 | +0.0290 | +0.0225 to +0.0356 | +36.6 (+27.2 to +46.6) | <0.001 |
| week 2 | 0.1003 | 0.0789 | +0.0214 | +0.0150 to +0.0280 | +27.2 (+18.1 to +37.1) | <0.001 |
| week 3 | 0.0954 | 0.0851 | +0.0103 | +0.0039 to +0.0169 | +12.0 (+4.4 to +20.8) | 0.002 |
| week 4 | 0.0904 | 0.0790 | +0.0114 | +0.0054 to +0.0180 | +14.4 (+6.6 to +23.7) | <0.001 |
| week 5 | 0.0883 | 0.0801 | +0.0082 | +0.0020 to +0.0148 | +10.2 (+2.4 to +19.1) | 0.011 |
| week 6 | 0.0917 | 0.0815 | +0.0102 | +0.0040 to +0.0167 | +12.5 (+4.7 to +21.1) | 0.002 |
| week 7 | 0.0880 | 0.0819 | +0.0061 | -0.0006 to +0.0125 | +7.5 (-0.7 to +15.8) | 0.069 |
| week 8 | 0.0842 | 0.0843 | -0.0000 | -0.0062 to +0.0061 | -0.0 (-7.1 to +7.5) | 1.000 |

![Weekly lift](experiment_weekly.png)

### Early versus late
| Period | Free | Control | Difference | 95% CI | Lift % (95% CI) | p |
|---|---:|---:|---:|---|---|---:|
| Weeks 1–4 | 0.3945 | 0.3224 | +0.0721 | +0.0559 to +0.0894 | +22.4 (+16.8 to +28.5) | <0.001 |
| Weeks 5–8 | 0.3522 | 0.3277 | +0.0244 | +0.0081 to +0.0415 | +7.5 (+2.4 to +12.9) | 0.004 |
| Early minus late | 0.0424 | -0.0053 | +0.0477 | +0.0320 to +0.0634 | — | <0.001 |

The effect was stronger in weeks 1–4 than in weeks 5–8. The change in effect was +0.0477 orders per user (CI: +0.0320 to +0.0634), consistent with fading novelty. Week 8 was essentially flat, but its interval still allows a small positive or negative effect. Eight weeks cannot establish what happens afterward.

## 5. Why the fixed night store cost is left out
The fixed cost is Rs 2,300 per night-enabled store per night, whether the store receives zero or 50 orders. Both groups share the same stores, and the experiment did not change this fixed cost.

M2 allocates that cost across orders. A group with more orders can therefore appear to have a lower allocated cost per order even though the underlying fixed cost is unchanged. Including the allocation in the group comparison could obscure the variable economics of the fee.

The fixed cost still matters for the overall decision. Across all 29,343 night orders, reported margin before store cost was Rs 1,429,287, against Rs 2,060,800 in store cost (M2). Overall, night contribution does not cover the store cost.

## 6. What could make these results wrong?
1. Randomization: Prior buyer share and signup age differ between groups (p = 0.003 and 0.013). Adjustment leaves the conclusions similar, but unmeasured differences remain possible.
2. Novelty: Lift fell from +37% to approximately zero. The 14.9% average combines a strong early effect with weaker later weeks. There is no post-week-8 evidence.
3. Only one price comparison: Free versus Rs 25. The experiment does not estimate the effect of Rs 10 or Rs 15.
4. Short horizon; habit untested: The fee was not reinstated, so the experiment cannot show whether customers continue ordering after free delivery ends.
5. Cost assumptions: Rider cost is fixed by hour; actual incremental rider cost could differ. Refunds are not deducted from the main margin; M2 reports sensitivity.
6. Delivered orders only: Cancelled and refunded records are excluded from the outcome analysis. Delivered shares were 91.3% control and 91.6% free; refunded shares were 5.0% and 4.3%. The difference could slightly favor free delivery.
7. Shared stores and riders: If additional free orders slow service for control users, the estimated effect could be slightly overstated.
8. Time zone: legacy_pos timestamps are assumed UTC and app timestamps IST. Errors could move boundary orders between night and day.
9. Multiple tests: About 30 tests and 95% intervals are reported without multiplicity correction. Very small p-values are more convincing than marginal weekly results.
10. Dataset version: All values match v1.1; only the formatting of `orders.csv` differs.
