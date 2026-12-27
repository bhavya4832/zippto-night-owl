# Data Quality Report

## 1. What I found and how I cleaned the data

The raw orders file contained 340,249 rows. I checked for inconsistent
city names, mixed time zones, repeated order IDs, test orders, refunds
and cancelled orders. After cleaning, 316,981 rows remained for the
delivered-orders analysis.

| Issue | Rows affected | What I did | Rows before | Rows after |
|---|---:|---|---:|---:|
| City names appeared in 13 different forms, sometimes with extra spaces | 102,359 | Trimmed spaces, converted names to lowercase and mapped them to four standard city names | 340,249 | 340,249 |
| UTC timestamps from legacy_pos were mixed with IST timestamps from app | 102,224 | Standardized timestamps to UTC and derived IST timestamps for analysis | 340,249 | 340,249 |
| Repeated order IDs | 3,702 | Kept one canonical row per order_id | 340,249 | 336,547 |
| Test orders | 900 | Excluded them from analysis and retained them in an audit file | 336,547 | 335,647 |
| Refunds recorded as separate negative rows | 10,005 | Moved the refund amount to the original order | 335,647 | 325,642 |
| Cancelled orders | 8,661 | Excluded them from the delivered-orders dataset | 325,642 | 316,981 |

The city-name and time-zone counts refer to affected rows in the
original, uncleaned file. These fixes standardized values without
removing rows.

## 2. Assumptions used during cleaning

-   I treated legacy_pos timestamps as UTC and app timestamps as IST.
    This was an assumption; it was not explicitly stated in the dataset.
-   I used the first occurrence of each repeated order ID as the
    canonical row, assuming the business fields agreed across repeated
    records.
-   I assigned each refund to the same night/day category and analysis
    period as its original order.
-   The file used for this analysis was identified as v1. All values match v1.1; only the formatting of `orders.csv` differs.

## 3. Business logic validation

After cleaning, I checked for the following inconsistencies. None of
these checks returned failing rows.

| Validation check | Rows failing |
|---|---:|
| Negative GMV outside refund records | 0 |
| Refund rows that were not negative | 0 |
| Refund amount greater than the original order amount | 0 |
| Discount below zero or greater than GMV | 0 |
| Discount not equal to 15%, capped at Rs 75 | 0 |
| Delivery fee other than Rs 0, Rs 15 or Rs 25 | 0 |
| Delivered order without a delivery time | 0 |
| Cancelled or refund row with a delivery time | 0 |
| Delivery time of zero or less, or more than 120 minutes | 0 |
| Order city different from store city | 0 |
| Order city different from rider city | 0 |
| Order placed before customer signup | 0 |
| Night order before launch | 0 |
| Night order assigned to a store not open at night | 0 |

These checks did not flag violations under the validation rules used.
They do not independently confirm the timestamp assumptions.
