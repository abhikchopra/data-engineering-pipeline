CREATE TABLE analytics.raw_events (
    event_id STRING,
    event_timestamp TIMESTAMP,
    user_id STRING,
    session_id STRING,
    event_name STRING,
    feature_name STRING,
    platform STRING,
    country STRING,
    metadata STRING
);