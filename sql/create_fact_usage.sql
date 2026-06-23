CREATE OR REPLACE TABLE analytics.fact_usage AS

SELECT
    event_id,
    event_timestamp,
    user_id,
    session_id,
    event_name,
    feature_name,
    platform,
    country
FROM analytics.raw_events;