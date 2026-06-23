SELECT
    DATE(event_timestamp) AS event_date,
    COUNT(DISTINCT user_id) AS dau
FROM analytics.fact_usage
GROUP BY event_date
ORDER BY event_date;