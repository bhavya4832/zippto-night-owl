# Bonus: do night users also order more during the day?

Created by `bonus_day_orders.py`. Do not edit by hand.

## Definitions

- Orders: cleaned, delivered, non-test. Day order = 04:00 to 23:59 IST.
- Before = 3 August to 27 September 2026. After = 28 September to 22 November 2026 (8 weeks each).
- Night user = at least one delivered night order since launch. Everyone else is an "other user",
  including users with no orders at all.
- All 42,000 assigned users are counted. All signed up by 3 August.

## 1. Day orders per user (association only)

| Users | Number | Day orders per user, 8 weeks before | 8 weeks after | Change |
|---|---|---|---|---|
| Night users | 8,968 | 3.454 | 3.439 | -0.015 |
| Other users | 33,032 | 3.399 | 3.437 | +0.038 |
| All users | 42,000 | 3.411 | 3.438 | +0.027 |

The unmatched change gap (night minus other) is -0.053 day orders per user over 8 weeks.

## 2. Matched on day orders before launch (association only)

Night users are compared with other users who had exactly the same number of day orders before
launch. The gaps are averaged, weighted by the number of night users at each level.

**Night users' change minus other users' change: -0.032 day orders per user over 8 weeks
(95% CI -0.089 to +0.025).**

8,968 of 8,968 night users have a match. The interval is a bootstrap
(5,000 resamples of users, seed 42).

## 3. Experiment: effect of free night delivery on day orders (cause)

| Day orders per assigned user | Free delivery | Control | Difference | 95% CI | p-value |
|---|---|---|---|---|---|
| 8 weeks after (main result) | 3.454 | 3.421 | +0.033 | -0.026 to +0.091 | 0.275 |
| 8 weeks before (balance check) | 3.408 | 3.414 | -0.007 | -0.065 to +0.052 | 0.826 |
| Change, after minus before | 0.046 | 0.007 | +0.039 | -0.011 to +0.089 | 0.125 |

Free night delivery shows no clear change (the interval includes zero) in day orders per user.
The share of users who became night users was 21.5% with free delivery
and 21.2% in control.
The top of the interval, +0.091, is 2.7% of the control average, so a much larger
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
