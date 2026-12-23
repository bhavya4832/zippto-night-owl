# Data quality report

| Issue | Rows affected | Fix | Rows before | Rows after |
|---|---:|---|---:|---:|
| City spelled 13 ways, some with spaces | 102,359 | Trim, lowercase, map to 4 cities | 340,249 | 340,249 |
| UTC (legacy_pos) mixed with IST (app) | 102,224 | Store UTC, derive IST | 340,249 | 340,249 |
| Repeated order IDs | 3,702 | One canonical row per order_id | 340,249 | 336,547 |
| Test orders | 900 | Excluded, kept in audit file | 336,547 | 335,647 |
| Refunds stored as negative rows | 10,005 | Amount moved to original order | 335,647 | 325,642 |
| Cancelled orders | 8,661 | Excluded from delivered orders | 325,642 | 316,981 |

Rows affected by city spelling and time zone are counted on raw rows.

## Assumptions
- legacy_pos timestamps are UTC and app timestamps are IST (not stated in the dataset).
- The first row in file order is the canonical row; all business fields agree across repeats.
- A refund belongs to the night/day and period of its original order.
- The provided zip is v1; the brief links to v1.1, which has not been compared.

## Business logic checks (rows failing)

| Check | Rows |
|---|---:|
| negative GMV outside refunds | 0 |
| refund rows that are not negative | 0 |
| refund bigger than the order | 0 |
| discount below 0 or above GMV | 0 |
| discount not equal to 15% capped at Rs 75 | 0 |
| delivery fee not 0, 15 or 25 | 0 |
| delivered without delivery time | 0 |
| cancelled or refund row with delivery time | 0 |
| delivery time of 0 or less, or over 120 min | 0 |
| order city differs from store city | 0 |
| order city differs from rider city | 0 |
| order before customer signup | 0 |
| night order before launch | 0 |
| night order at a store not open at night | 0 |
