-- Q2: Net GMV (GMV minus refunds) by city since launch, ranked.
-- refund_amount is stored on the original order (positive number).
SELECT city AS item, round(sum(gmv - refund_amount), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28'
GROUP BY city
ORDER BY value DESC;
