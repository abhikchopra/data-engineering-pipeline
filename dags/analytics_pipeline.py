from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="analytics_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["week4", "analytics"]
) as dag:

    generate_events = BashOperator(
        task_id="generate_events",
        bash_command="""
        cd /Users/abhikchopra/Documents/week4-ai-analytics-platform &&
        source .venv/bin/activate &&
        python etl/generate_events.py
        """
    )

    load_events = BashOperator(
        task_id="load_events",
        bash_command="""
        cd /Users/abhikchopra/Documents/week4-ai-analytics-platform &&
        source .venv/bin/activate &&
        python etl/load_events.py
        """
    )

    generate_events >> load_events