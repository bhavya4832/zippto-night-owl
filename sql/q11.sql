-- Q11: How many raw rows have timestamps stamped in UTC?
-- Counted from the RAW file: UTC timestamps end with "Z".
SELECT 'utc_rows' AS item, count(*) AS value
FROM read_csv('data/raw/orders.csv', header = true, all_varchar = true)
WHERE created_at LIKE '%Z';
