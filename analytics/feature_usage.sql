SELECT
    feature_name,
    COUNT(*) AS total_usage
FROM analytics.fact_usage
GROUP BY feature_name
ORDER BY total_usage DESC;