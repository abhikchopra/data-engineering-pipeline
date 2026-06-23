SELECT
    FORMAT_DATE(
        '%Y-%m',
        DATE(event_timestamp)
    ) AS month,
    COUNT(DISTINCT user_id) AS mau
FROM analytics.fact_usage
GROUP BY month
ORDER BY month;