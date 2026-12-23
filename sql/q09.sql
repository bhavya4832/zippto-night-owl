-- Q9: Refund rate (refunded GMV as % of GMV) for night and day orders since launch.
SELECT CASE WHEN hour(created_at_ist) < 4 THEN 'night' ELSE 'day' END AS item,
       round(100 * sum(refund_amount) / sum(gmv), 3) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY item
ORDER BY item DESC;
