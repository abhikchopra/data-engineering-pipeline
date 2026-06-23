SELECT
    event_name,
    COUNT(DISTINCT user_id) AS users
FROM analytics.fact_usage
GROUP BY event_name
ORDER BY users DESC;