-- Q5: On-time % (delivered within the promised minutes) for night and day orders since launch.
SELECT CASE WHEN hour(created_at_ist) < 4 THEN 'night' ELSE 'day' END AS item,
       round(100 * avg((delivered_minutes <= promised_minutes)::INT), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY item
ORDER BY item DESC;
