-- Q4: Average order value (GMV) of night and of day orders since launch.
SELECT CASE WHEN hour(created_at_ist) < 4 THEN 'night' ELSE 'day' END AS item, round(avg(gmv), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY item
ORDER BY item DESC;
