-- Q3: Share of orders since launch that are night orders (%).
-- Night = hour 0, 1, 2 or 3 in IST.
SELECT 'night_share_pct' AS item, round(100.0 * avg((hour(created_at_ist) < 4)::INT), 2) AS value
FROM read_csv_auto('data/processed/orders_delivered.csv')
WHERE created_at_ist >= TIMESTAMP '2026-09-28';
