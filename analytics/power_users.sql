SELECT
    user_id,
    COUNT(*) AS total_events
FROM analytics.fact_usage
GROUP BY user_id
ORDER BY total_events DESC
LIMIT 10;