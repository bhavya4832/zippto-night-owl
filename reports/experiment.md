# Experiment readout (M4): free night delivery vs control

**Answer: free night delivery lifts night orders, but the lift fades, and the fee it gives up costs more than the extra orders earn.**
- Night orders per assigned user: 0.747 (free) vs 0.650 (control), a lift of +14.9% (95% CI +10.1% to +19.9%), p <0.001.
- The extra orders come mostly from users who order at night more often, not from new night users: conversion moved only +0.35 points (CI -0.41 to +1.14, p 0.382).
- Night margin per assigned user **fell** by Rs 12.48 (CI -14.17 to -10.83), before store cost. Rough split: the extra orders add about Rs 3.6 per user, but the Rs 25 fee given up on the orders that would have come anyway costs about Rs 16.3 per user.
- It is **not** just a shift from day: day orders per user did not fall (+0.033, CI -0.028 to +0.090). Total orders rose by 0.129 per user, but total margin per user is lower by Rs 7.47 (CI -13.77 to -1.20, p 0.023).
- **Novelty:** the weekly lift drops from +37% in week 1 to 0% in week 8 (CI -7% to +7%). The 14.9% average over 8 weeks is higher than what we should expect later.

Setup: 42,000 assigned users (all included, also those with no orders), delivered orders only, effects since 28 Sep 2026 (8 full weeks). All tests are by user: 95% intervals from 2,000 bootstrap resamples of users, p-values from 2,000 permutations of the group labels, seed 42. The smallest possible p-value is therefore 0.0005 (shown as <0.001).

## 1. Was the split random?
Group sizes: 21,098 free delivery and 20,902 control. Share in free = 0.5023, p = 0.341 against 50/50. The sizes are fine.

Before launch (same users, orders before 28 Sep):

| | free delivery | control | difference | 95% CI | p-value |
|---|---|---|---|---|---|
| orders per user (before launch) | 3.4076 | 3.4141 | -0.0065 | -0.0661 to +0.0504 | 0.820 |
| share who ordered before launch | 0.8682 | 0.8577 | +0.0105 | +0.0037 to +0.0170 | 0.003 |
| AOV before launch (Rs) | 575.71 | 577.87 | -2.16 | -4.99 to +0.75 | 0.136 |
| days since signup at launch | 253.6172 | 256.5688 | -2.9516 | -5.2182 to -0.7569 | 0.013 |

City mix (% of group; chi-square p = 0.492):

| city | control | free delivery |
|---|---|---|
| Bengaluru | 34.06 | 34.39 |
| Gurugram | 18.17 | 17.67 |
| Hyderabad | 17.85 | 17.67 |
| Mumbai | 29.92 | 30.27 |

**Warning:** orders per user, AOV and city are balanced, but two checks are uneven: the share who ordered before launch (86.8% vs 85.8%, p 0.003) and days since signup (p 0.013). With 5 checks, one p below 0.05 by chance is normal. Two is a reason to check. Holding these differences equal (regression with pre-launch orders, pre-launch buyer, days since signup and city), the results do not change:

| | difference | 95% CI | p-value |
|---|---|---|---|
| Night orders per user | +0.0969 | +0.0673 to +0.1266 | <0.001 |
| Night margin per user (Rs) | -12.4928 | -14.1722 to -10.8135 | <0.001 |
| Total margin per user (Rs) | -7.1217 | -12.2973 to -1.9461 | 0.007 |

So the imbalance is small and does not explain the effect. We still list it as a risk below.

## 2. Effect since launch, night orders (free delivery minus control)
Margin = 22% x (gmv - discount) + delivery fee - rider cost by hour - 7 packaging, **without** the fixed night store cost.

| | free delivery | control | difference | 95% CI | lift % (95% CI) | p-value |
|---|---|---|---|---|---|---|
| Night conversion (share with 1+ night order) | 0.2153 | 0.2118 | +0.0035 | -0.0041 to +0.0114 | +1.7 (-1.9 to +5.5) | 0.382 |
| Night orders per assigned user | 0.7467 | 0.6501 | +0.0966 | +0.0668 to +0.1264 | +14.9 (+10.1 to +19.9) | <0.001 |
| Night AOV (Rs, per order) | 475.54 | 474.54 | +0.99 | -4.04 to +6.28 | +0.2 (-0.8 to +1.3) | 0.711 |
| Night margin per assigned user (Rs) | 27.82 | 40.30 | -12.48 | -14.17 to -10.83 | -31.0 (-34.2 to -27.5) | <0.001 |
| Night margin per night order (Rs) | 37.26 | 61.99 | -24.73 | -25.81 to -23.57 | -39.9 (-41.4 to -38.4) | <0.001 |

AOV is the same in both groups. Conversion barely moved (its interval still allows a small rise), so the lift is mostly frequency: people who already order at night order more. Each extra free order still earns about Rs 37 before store cost, but the margin per order is Rs 25 lower for all night orders, because the Rs 25 fee is gone.

## 3. Did night orders only move from the day?
| | free delivery | control | difference | 95% CI | lift % (95% CI) | p-value |
|---|---|---|---|---|---|---|
| Day orders per assigned user | 3.4539 | 3.4213 | +0.0326 | -0.0285 to +0.0897 | +1.0 (-0.8 to +2.6) | 0.273 |
| Day conversion (share with 1+ day order) | 0.8657 | 0.8653 | +0.0004 | -0.0064 to +0.0067 | +0.0 (-0.7 to +0.8) | 0.900 |
| Day margin per assigned user (Rs) | 336.55 | 331.54 | +5.01 | -1.21 to +11.01 | +1.5 (-0.4 to +3.3) | 0.104 |
| Total orders per assigned user (day + night) | 4.2006 | 4.0714 | +0.1292 | +0.0618 to +0.1926 | +3.2 (+1.5 to +4.8) | <0.001 |
| Total margin per assigned user (Rs) | 364.37 | 371.84 | -7.47 | -13.77 to -1.20 | -2.0 (-3.7 to -0.3) | 0.023 |

Day orders and day conversion did not fall, so there is no sign that free night delivery took orders from the day. The extra night orders are additional orders. Total margin per user is still lower because the Rs 25 fee is given up on every night order, including the ones that would have happened anyway.

## 4. Novelty: lift by week since launch
| | free delivery | control | difference | 95% CI | lift % (95% CI) | p-value |
|---|---|---|---|---|---|---|
| week 1 | 0.1084 | 0.0794 | +0.0290 | +0.0225 to +0.0356 | +36.6 (+27.2 to +46.6) | <0.001 |
| week 2 | 0.1003 | 0.0789 | +0.0214 | +0.0150 to +0.0280 | +27.2 (+18.1 to +37.1) | <0.001 |
| week 3 | 0.0954 | 0.0851 | +0.0103 | +0.0039 to +0.0169 | +12.0 (+4.4 to +20.8) | 0.002 |
| week 4 | 0.0904 | 0.0790 | +0.0114 | +0.0054 to +0.0180 | +14.4 (+6.6 to +23.7) | <0.001 |
| week 5 | 0.0883 | 0.0801 | +0.0082 | +0.0020 to +0.0148 | +10.2 (+2.4 to +19.1) | 0.011 |
| week 6 | 0.0917 | 0.0815 | +0.0102 | +0.0040 to +0.0167 | +12.5 (+4.7 to +21.1) | 0.002 |
| week 7 | 0.0880 | 0.0819 | +0.0061 | -0.0006 to +0.0125 | +7.5 (-0.7 to +15.8) | 0.069 |
| week 8 | 0.0842 | 0.0843 | -0.0000 | -0.0062 to +0.0061 | -0.0 (-7.1 to +7.5) | 1.000 |

![Weekly lift](experiment_weekly.png)

Early against late:

| | free delivery | control | difference | 95% CI | lift % (95% CI) | p-value |
|---|---|---|---|---|---|---|
| weeks 1-4: night orders per user | 0.3945 | 0.3224 | +0.0721 | +0.0559 to +0.0894 | +22.4 (+16.8 to +28.5) | <0.001 |
| weeks 5-8: night orders per user | 0.3522 | 0.3277 | +0.0244 | +0.0081 to +0.0415 | +7.5 (+2.4 to +12.9) | 0.004 |
| difference (free - control), early minus late | 0.0424 | -0.0053 | +0.0477 | +0.0320 to +0.0634 | - | <0.001 |

The effect in weeks 1-4 is larger than in weeks 5-8, and the change (+0.0477 orders per user, CI +0.0320 to +0.0634) is clearly not zero. This is a novelty effect: free delivery attracted extra orders at first, and the extra fades. Weeks 7-8 are no longer clearly different from control (week 8 lift -0.0%, CI -7.1% to +7.5%). We cannot tell from 8 weeks whether the lift is gone or just small.

## 5. Why the fixed night store cost is left out
The night store cost is a fixed Rs 2,300 per night-enabled store per night. It is paid whether a store gets 0 or 50 orders, and both groups order from the same stores. The fee experiment did not change it.
M2 spread this cost over the orders, so a group with more orders would show a lower cost per order. That is an effect of the way we divide, not of free delivery, and it would hide the real cost of the free fee.
So this readout compares the margin that depends on the experiment. The store cost still matters for the go / no-go decision: night margin before store cost over all 29,343 night orders is Rs 1,429,287, against a store cost of Rs 2,060,800 (M2). Overall, night does not cover its stores.

## 6. What could make these results wrong
1. **Randomisation is not perfect.** Share who ordered before launch and signup age differ between groups (p 0.003 and 0.013). Adjusting for them changes nothing, but differences we cannot see could still exist.
2. **Novelty.** The lift fell from +37% to 0%. The overall 14.9% is an average of a fading effect. We have no data after week 8.
3. **Only one price test.** Free vs Rs 25. We do not know the effect of Rs 10 or Rs 15.
4. **Short horizon, "habit" not tested.** Growth's habit idea would show as orders that stay after the fee returns. The experiment never brought the fee back, so it cannot test that.
5. **Cost assumptions.** Rider cost per order is a flat figure by hour. The real cost of an extra night order may be different. Refunds are not subtracted from margin (M2 shows the sensitivity).
6. **Delivered orders only.** Cancelled and refunded orders are dropped. At night, the delivered share is about the same in the two groups (91.3% control, 91.6% free delivery), but the refunded share is a little lower in the free group (4.3% vs 5.0%), which could favour free delivery slightly.
7. **Shared stores and riders.** Both groups use the same night stores. If extra free-delivery orders slow down service for control users, control would be a little lower, and the true effect a little smaller.
8. **Time zone assumption.** `legacy_pos` timestamps are treated as UTC and `app` timestamps as IST. If this is wrong, some orders near 00:00 and 04:00 move between night and day.
9. **Many tests.** We report about 30 tests and 95% intervals without correcting for that. The main results are far from the limit (p below 0.001), but single weekly results (for example week 5) are less safe.
10. **Dataset version.** The v1.1 check is still open (to-do item 1). If the data changes, this notebook must be rerun.
