SELECT
    session_id,
    COUNT(*) AS events_per_session
FROM analytics.fact_usage
GROUP BY session_id
ORDER BY events_per_session DESC;