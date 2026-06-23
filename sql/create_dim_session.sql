CREATE OR REPLACE TABLE analytics.dim_session AS

SELECT DISTINCT
    session_id,
    user_id
FROM analytics.raw_events;