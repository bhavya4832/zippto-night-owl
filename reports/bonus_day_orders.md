Bonus analysis: Do night users also order more during the day?
==============================================================

The short answer is: the data does not show a clear increase in daytime ordering from free night delivery. Users who placed night orders did not increase their daytime orders more than other users. However, that comparison is not causal. The randomized experiment provides a stronger answer about free delivery versus the Rs 25 fee, and its confidence interval includes zero.

This analysis comes from bonus_day_orders.py. It uses cleaned, delivered, non-test orders. Daytime means 04:00 to 23:59 IST. The eight weeks before launch run from 3 August to 27 September 2026; the eight weeks after run from 28 September to 22 November 2026.

A night user is someone who placed at least one delivered night order since launch. Everyone else is an other user, including people with no orders. All 42,000 assigned users are included, and all had signed up by 3 August.

1. How daytime orders changed before and after launch
=====================================================

First, I compared average daytime orders per user in the two periods. This describes the pattern, but it cannot establish that night ordering caused it.

| Users | Number | Before (8 weeks) | After (8 weeks) | Change |
| --- | --- | --- | --- | --- |
| Night users | 8,968 | 3.454 | 3.439 | -0.015 |
| Other users | 33,032 | 3.399 | 3.437 | +0.038 |
| All users | 42,000 | 3.411 | 3.438 | +0.027 |

Night users averaged 3.454 daytime orders before launch and 3.439 after it, a small decrease of 0.015. Other users increased from 3.399 to 3.437, a gain of 0.038. Across all users, the average rose by 0.027.

The difference between the two changes was -0.053 daytime orders per user over eight weeks. In simple terms, night users' daytime ordering moved slightly less favorably than that of other users. The gap is small, and this comparison alone does not explain why it occurred.

2. Comparing users with the same daytime history
================================================

A simple before-and-after comparison can be misleading if the two groups already had different ordering habits. To make the comparison fairer on observed history, each night user was compared with other users who had exactly the same number of daytime orders before launch. The differences were then weighted by the number of night users at each prior-order level.

After matching, the difference in change was -0.032 daytime orders per user over eight weeks, with a 95% confidence interval from -0.089 to +0.025. All 8,968 night users had a match. The interval was estimated using 5,000 bootstrap resamples of users, with seed 42.

The interval includes zero, so the matched analysis does not establish a clear difference. It also does not prove there was no difference. Matching controls for past daytime order counts, not for every factor that affects whether someone becomes a night user.

3. What the randomized experiment tells us
==========================================

The strongest evidence comes from comparing users assigned free night delivery with users assigned the Rs 25 night fee. Assignment was randomized rather than chosen by users. This identifies the effect of the free-delivery offer relative to the fee, not the effect of introducing night delivery itself.

| Day orders per assigned user | Free delivery | Control | Difference | 95% CI | p-value |
| --- | --- | --- | --- | --- | --- |
| After: main result | 3.454 | 3.421 | +0.033 | -0.026 to +0.091 | 0.275 |
| Before: balance check | 3.408 | 3.414 | -0.007 | -0.065 to +0.052 | 0.826 |
| Change: after minus before | 0.046 | 0.007 | +0.039 | -0.011 to +0.089 | 0.125 |

In the eight weeks after launch, the free-delivery group averaged 3.454 daytime orders per assigned user, compared with 3.421 in control. The difference was +0.033, with a 95% confidence interval from -0.026 to +0.091 and a p-value of 0.275. The estimate is slightly positive, but the data does not distinguish it clearly from zero.

The before-launch balance check was also close: the difference was -0.007, with a confidence interval from -0.065 to +0.052 and p = 0.826. Comparing the change from before to after gives a difference of +0.039, with an interval from -0.011 to +0.089 and p = 0.125. Neither result establishes a clear increase.

The share of users who became night users was 21.5% in the free-delivery group and 21.2% in control. The upper end of the main daytime-order interval, +0.091, is about 2.7% of the control average. That places a rough upper bound on the increase supported by this interval; it is not a guarantee that larger effects are impossible.

An earlier check in reports/experiment.md found imbalances on two other measures, so the change row should be read alongside the main post-launch result rather than treated as a substitute for it.

4. Which comparisons can support a causal conclusion?
=====================================================

| Comparison | What it shows | Why |
| --- | --- | --- |
| Night users vs other users | Association | Users became night users through their own behavior. |
| Matched night vs other users | Association | Matching controls for past daytime orders, not later selection. |
| Free delivery vs Rs 25 control | Causal effect of the offer under random assignment | The experiment assigned the pricing offer rather than users choosing it. |

The distinction matters. The experiment can estimate whether offering free night delivery changes daytime ordering compared with charging Rs 25. Both groups had access to night delivery. Therefore, it cannot tell us whether launching night delivery at all increased or decreased daytime orders.

5. Why defining night users after launch creates bias
=====================================================

The night-user label is based on what people did after launch, during the same period in which daytime orders are measured. That creates a selection problem.

A user who stayed active after launch had more opportunities to place a night order and be classified as a night user. A user who stopped ordering could not enter that group and would be classified as an other user. By itself, this selection can make night users look more active during the day even if night delivery had no effect.

Matching on pre-launch daytime orders does not remove this problem. Two users with identical past order counts can differ in how busy they became, how interested they remained, or how often they opened the app after launch.

Other forces could work in the opposite direction. For example, a night order might replace a daytime order. The data cannot determine the size or direction of the combined bias. Opposing effects can even cancel out, making a near-zero gap misleading.

That is why the first two analyses should not be used to claim that night delivery changed daytime demand. They describe an association between user groups defined by later behavior, not the effect of night delivery itself.

Conclusion
==========

There is no clear evidence in the randomized comparison that free night delivery increased daytime orders relative to the Rs 25 fee. The estimated difference was small and positive, but the confidence interval includes zero.

The observational comparisons also show no clear positive pattern, but they are not suitable for causal claims. Since there was no group without access to night delivery, this analysis cannot establish whether launching night delivery itself changed daytime ordering.

For the business decision, the defensible wording is: the experiment found no clear daytime-order increase from offering free night delivery instead of charging Rs 25. Do not turn that into a claim that night delivery has no effect on daytime demand.
