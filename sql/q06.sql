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
