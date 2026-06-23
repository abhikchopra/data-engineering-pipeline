SCHEMA = """
Dataset: analytics

Table: fact_usage

Columns:
- event_id
- event_timestamp
- user_id
- session_id
- event_name
- feature_name
- platform
- country

Table: dim_user

Columns:
- user_id
- country

Table: dim_session

Columns:
- session_id
- user_id
"""