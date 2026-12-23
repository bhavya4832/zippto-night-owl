-- Q8: Night repeat rate: of customers with a night order since launch, % who placed 2 or more.
SELECT 'night_repeat_pct' AS item, round(100 * avg((n >= 2)::INT), 2) AS value
FROM (
  SELECT customer_id, count(*) AS n
  FROM read_csv_auto('data/processed/orders_delivered.csv')
  WHERE created_at_ist >= TIMESTAMP '2026-09-28' AND hour(created_at_ist) < 4
  GROUP BY customer_id);
