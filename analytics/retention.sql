SELECT
    user_id,
    COUNT(DISTINCT DATE(event_timestamp)) AS active_days
FROM analytics.fact_usage
GROUP BY user_id
ORDER BY active_days DESC;