-- Q1: How many delivered orders are there after cleaning (all 16 weeks)?
-- Uses the cleaned file written by notebook 02.
SELECT 'delivered_orders' AS item, count(*) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE status = 'DELIVERED';
