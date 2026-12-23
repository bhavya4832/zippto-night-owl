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
