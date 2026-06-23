from google.cloud import bigquery
import pandas as pd

PROJECT_ID = "analytics-gcp-500020"
DATASET = "analytics"
TABLE = "raw_events"

df = pd.read_csv("data/events.csv")

df = pd.read_csv("data/events.csv")

df["event_timestamp"] = pd.to_datetime(
    df["event_timestamp"]
)

print(f"Rows read from CSV: {len(df)}")

client = bigquery.Client(project=PROJECT_ID)

table_id = f"{PROJECT_ID}.{DATASET}.{TABLE}"

job = client.load_table_from_dataframe(
    df,
    table_id
)

job.result()

print(f"Loaded {len(df)} rows into {table_id}")