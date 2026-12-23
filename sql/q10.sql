-- Q10: How many duplicate order rows were removed?
-- Counted from the RAW file: all rows minus the distinct order_ids (refund rows have their own id "<order_id>-R").
SELECT 'duplicate_rows' AS item, count(*) - count(DISTINCT order_id) AS value
FROM read_csv('data/raw/orders.csv', header = true, all_varchar = true);
