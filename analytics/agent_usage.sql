SELECT
    DATE(event_timestamp) AS event_date,
    COUNT(*) AS agent_runs
FROM analytics.fact_usage
WHERE feature_name = 'agent'
GROUP BY event_date
ORDER BY event_date;