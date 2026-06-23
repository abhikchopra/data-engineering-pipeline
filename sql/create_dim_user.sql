CREATE OR REPLACE TABLE analytics.dim_user AS

SELECT
    user_id,
    ANY_VALUE(country) AS country
FROM analytics.raw_events
GROUP BY user_id;