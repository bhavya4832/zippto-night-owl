# The 12 business questions: what the numbers mean

Night means 00:00 to 04:00 IST. “Since launch” means from 28 September 2026 onward. Unless noted otherwise, the answers use cleaned, delivered orders. Q10 and Q11 use the raw file.

The reported answers come from reports/answers.csv, and the SQL below is copied from the files in sql/ without changes. To rebuild the outputs, run: python run_pipeline.py.

A note on night store costs (Q6 and Q7): The cost sheet describes allocating the night store cost across each store-night’s orders. The queries instead pool this cost by city and spread it across each city’s night orders, including the cost of store-nights with zero orders. The total cost is the same, so the city and night/day averages are unchanged.


## Q1. How many delivered orders are there after cleaning (all 16 weeks)?

After cleaning the data, we were left with 316,981 delivered orders. This is the final count used for the delivered-order analysis across the full 16-week period.

- Delivered orders: 316,981

SQL query (unchanged):

```sql
-- Q1: How many delivered orders are there after cleaning (all 16 weeks)?
-- Uses the cleaned file written by notebook 02.
SELECT 'delivered_orders' AS item, count(*) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE status = 'DELIVERED';
```


## Q2. Net GMV (GMV minus refunds) by city since launch, ranked.

Bengaluru generated the highest net GMV since launch, followed by Mumbai. Gurugram and Hyderabad were relatively close. Net GMV here means GMV after subtracting the refund amount.

- Bengaluru: Rs 32,123,771.74
- Mumbai: Rs 29,164,027.49
- Gurugram: Rs 17,017,372.66
- Hyderabad: Rs 16,815,852.52

SQL query (unchanged):

```sql
-- Q2: Net GMV (GMV minus refunds) by city since launch, ranked.
-- refund_amount is stored on the original order (positive number).
SELECT city AS item, round(sum(gmv - refund_amount), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY city
ORDER BY value DESC;
```


## Q3. Share of orders since launch that are night orders (%).

Night orders accounted for 16.89% of delivered orders since launch. In other words, roughly one in six delivered orders was placed during the midnight-to-4 AM window.

- Night order share: 16.89%

SQL query (unchanged):

```sql
-- Q3: Share of orders since launch that are night orders (%).
-- Night = hour 0, 1, 2 or 3 in IST.
SELECT 'night_share_pct' AS item, round(100.0 * avg((hour(created_at_ist) < 4)::INT), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28';
```


## Q4. Average order value (GMV) of night and of day orders since launch.

Night orders had a lower average GMV than daytime orders: Rs 475.08 compared with Rs 575.30. This means the average night basket was smaller in value.

- Night: Rs 475.08
- Day: Rs 575.30

SQL query (unchanged):

```sql
-- Q4: Average order value (GMV) of night and of day orders since launch.
SELECT CASE WHEN hour(created_at_ist) < 4 THEN 'night' ELSE 'day' END AS item, round(avg(gmv), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY item
ORDER BY item DESC;
```


## Q5. On-time % (delivered within the promised minutes) for night and day orders since launch.

Night deliveries were more likely to arrive within the promised time. The on-time rate was 80.31% at night versus 66.58% during the day. This describes the delivery performance of completed orders.

- Night: 80.31%
- Day: 66.58%

SQL query (unchanged):

```sql
-- Q5: On-time % (delivered within the promised minutes) for night and day orders since launch.
SELECT CASE WHEN hour(created_at_ist) < 4 THEN 'night' ELSE 'day' END AS item,
       round(100 * avg((delivered_minutes <= promised_minutes)::INT), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY item
ORDER BY item DESC;
```


## Q6. Contribution margin per order for night and day orders since launch.

Night delivery lost Rs 21.52 per delivered order on average, while daytime delivery generated Rs 97.17 per order. The gap is substantial. The calculation uses the goods margin, delivery fee, rider and packaging costs, and allocated night store cost; it does not separately deduct refunds in this query.

- Night: Rs -21.52
- Day: Rs 97.17

SQL query (unchanged):

```sql
-- Q6: Contribution margin per order for night and day orders since launch.
-- Margin = 22% x (gmv - discount) + delivery fee - rider cost by hour - packaging - night store cost.
-- The night store cost of a city is spread over that city's night orders (store-nights with no orders are included in the cost).
WITH
costs AS (SELECT * FROM read_json('data/raw/cost_sheet.json')),
orders AS (   -- delivered orders since launch, with their hour
  SELECT city, hour(created_at_ist) AS hr, created_at_ist, gmv, discount, delivery_fee
  FROM read_csv_auto('data/processed/orders_delivered.csv')
  WHERE created_at_ist >= TIMESTAMP '2026-09-28'),
nights AS (   -- number of nights from launch to the last order day
  SELECT count(*) AS n
  FROM generate_series(DATE '2026-09-28', (SELECT max(created_at_ist)::DATE FROM orders), INTERVAL 1 DAY)),
city_cost AS (   -- every night-enabled store pays the night cost for every night, also when it has no orders
  SELECT city, count(*) * (SELECT n FROM nights) * (SELECT night_store_cost_per_store_per_night_inr FROM costs) AS cost
  FROM read_csv_auto('data/raw/stores.csv')
  WHERE night_enabled
  GROUP BY city),
night_orders AS (SELECT city, count(*) AS n FROM orders WHERE hr < 4 GROUP BY city),
margin AS (
  SELECT o.city,
         CASE WHEN o.hr < 4 THEN 'night' ELSE 'day' END AS band,
         c.gross_margin_on_goods * (o.gmv - o.discount) + o.delivery_fee
           - r.rider_cost_per_order - c.packaging_cost_per_order
           - CASE WHEN o.hr < 4 THEN cc.cost / nor.n ELSE 0 END AS margin
  FROM orders o
  JOIN read_csv_auto('data/raw/cost_rider_by_hour.csv') r ON r.hour = o.hr
  CROSS JOIN costs c
  JOIN city_cost cc ON cc.city = o.city
  JOIN night_orders nor ON nor.city = o.city)
SELECT band AS item, round(avg(margin), 2) AS value FROM margin GROUP BY band ORDER BY band DESC;
```


## Q7. Which city has the most negative contribution margin per night order?

Hyderabad had the worst night contribution margin, losing Rs 52.14 per order on average. Gurugram was close behind at Rs 50.65 in losses. Mumbai and Bengaluru were much closer to break-even, with Bengaluru losing only Rs 1.77 per night order.

- Hyderabad: Rs -52.14
- Gurugram: Rs -50.65
- Mumbai: Rs -9.41
- Bengaluru: Rs -1.77

SQL query (unchanged):

```sql
-- Q7: Which city has the most negative contribution margin per night order? (first row = answer)
-- Same margin build-up as Q6.
WITH
costs AS (SELECT * FROM read_json('data/raw/cost_sheet.json')),
orders AS (   -- delivered orders since launch, with their hour
  SELECT city, hour(created_at_ist) AS hr, created_at_ist, gmv, discount, delivery_fee
  FROM read_csv_auto('data/processed/orders_delivered.csv')
  WHERE created_at_ist >= TIMESTAMP '2026-09-28'),
nights AS (   -- number of nights from launch to the last order day
  SELECT count(*) AS n
  FROM generate_series(DATE '2026-09-28', (SELECT max(created_at_ist)::DATE FROM orders), INTERVAL 1 DAY)),
city_cost AS (   -- every night-enabled store pays the night cost for every night, also when it has no orders
  SELECT city, count(*) * (SELECT n FROM nights) * (SELECT night_store_cost_per_store_per_night_inr FROM costs) AS cost
  FROM read_csv_auto('data/raw/stores.csv')
  WHERE night_enabled
  GROUP BY city),
night_orders AS (SELECT city, count(*) AS n FROM orders WHERE hr < 4 GROUP BY city),
margin AS (
  SELECT o.city,
         CASE WHEN o.hr < 4 THEN 'night' ELSE 'day' END AS band,
         c.gross_margin_on_goods * (o.gmv - o.discount) + o.delivery_fee
           - r.rider_cost_per_order - c.packaging_cost_per_order
           - CASE WHEN o.hr < 4 THEN cc.cost / nor.n ELSE 0 END AS margin
  FROM orders o
  JOIN read_csv_auto('data/raw/cost_rider_by_hour.csv') r ON r.hour = o.hr
  CROSS JOIN costs c
  JOIN city_cost cc ON cc.city = o.city
  JOIN night_orders nor ON nor.city = o.city)
SELECT city AS item, round(avg(margin), 2) AS value FROM margin WHERE band = 'night' GROUP BY city ORDER BY value;
```


## Q8. Night repeat rate: of customers with a night order since launch, % who placed 2 or more.

Among customers who placed at least one delivered night order since launch, 85.72% placed two or more. This is the repeat rate among night customers, not the percentage of all assigned users who ordered at night.

- Night repeat rate: 85.72%

SQL query (unchanged):

```sql
-- Q8: Night repeat rate: of customers with a night order since launch, % who placed 2 or more.
SELECT 'night_repeat_pct' AS item, round(100 * avg((n >= 2)::INT), 2) AS value
FROM (
  SELECT customer_id, count(*) AS n
  FROM read_csv_auto('data/processed/orders_delivered.csv')
  WHERE created_at_ist >= TIMESTAMP '2026-09-28' AND hour(created_at_ist) < 4
  GROUP BY customer_id);
```


## Q9. Refund rate (refunded GMV as % of GMV) for night and day orders since launch.

Night orders had a higher refund rate by value: 2.719% of GMV was refunded, compared with 1.810% during the day. This is based on refund amounts, not the number of refunded orders.

- Night: 2.719%
- Day: 1.810%

SQL query (unchanged):

```sql
-- Q9: Refund rate (refunded GMV as % of GMV) for night and day orders since launch.
SELECT CASE WHEN hour(created_at_ist) < 4 THEN 'night' ELSE 'day' END AS item,
       round(100 * sum(refund_amount) / sum(gmv), 3) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY item
ORDER BY item DESC;
```


## Q10. How many duplicate order rows were removed?

The raw file contained 3,702 duplicate rows by the report's definition: total rows minus distinct order IDs. Refund transactions have their own IDs ending in '-R', so they are treated as distinct IDs in this count.

- Duplicate rows: 3,702

SQL query (unchanged):

```sql
-- Q10: How many duplicate order rows were removed?
-- Counted from the RAW file: all rows minus the distinct order_ids (refund rows have their own id "<order_id>-R").
SELECT 'duplicate_rows' AS item, count(*) - count(DISTINCT order_id) AS value
FROM read_csv('data/raw/orders.csv', header = true, all_varchar = true);
```


## Q11. How many raw rows have timestamps stamped in UTC?

A total of 102,224 raw rows had timestamps ending in 'Z', which the query uses to identify UTC-stamped records. This count comes from the raw file before cleaning.

- UTC-stamped rows: 102,224

SQL query (unchanged):

```sql
-- Q11: How many raw rows have timestamps stamped in UTC?
-- Counted from the RAW file: UTC timestamps end with "Z".
SELECT 'utc_rows' AS item, count(*) AS value
FROM read_csv('data/raw/orders.csv', header = true, all_varchar = true)
WHERE created_at LIKE '%Z';
```


## Q12. Night orders per assigned user since launch, free delivery vs control, and the % lift.

The free-delivery group placed 0.7467 delivered night orders per assigned user, compared with 0.6501 in the control group. That is a 14.85% relative lift. Importantly, all assigned users are included, even those who placed no night orders.

- Free delivery: 0.7467
- Control: 0.6501
- Relative lift: 14.85%

SQL query (unchanged):

```sql
-- Q12: Night orders per assigned user since launch, free delivery vs control, and the % lift.
-- All assigned users count, also those with no night orders (LEFT JOIN, missing = 0).
WITH users AS (
  SELECT customer_id, experiment_group FROM read_csv_auto('data/raw/experiment_assignment.csv')),
night_orders AS (
  SELECT customer_id, count(*) AS n
  FROM read_csv_auto('data/processed/orders_delivered.csv')
  WHERE created_at_ist >= TIMESTAMP '2026-09-28' AND hour(created_at_ist) < 4
  GROUP BY customer_id),
per_group AS (
  SELECT u.experiment_group, sum(coalesce(n.n, 0)) * 1.0 / count(*) AS per_user
  FROM users u LEFT JOIN night_orders n ON n.customer_id = u.customer_id
  GROUP BY u.experiment_group)
SELECT item, value FROM (
  SELECT 1 AS ord, 'free_delivery' AS item, round(per_user, 4) AS value FROM per_group WHERE experiment_group = 'free_delivery'
  UNION ALL
  SELECT 2, 'control', round(per_user, 4) FROM per_group WHERE experiment_group = 'control'
  UNION ALL
  SELECT 3, 'lift_pct',
         round(100 * ((SELECT per_user FROM per_group WHERE experiment_group = 'free_delivery')
                    / (SELECT per_user FROM per_group WHERE experiment_group = 'control') - 1), 2))
ORDER BY ord;
```
