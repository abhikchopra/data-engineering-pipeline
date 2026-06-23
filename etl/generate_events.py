import pandas as pd
import random
from datetime import datetime, timedelta

NUM_EVENTS = 100

users = [f"user_{i}" for i in range(1, 21)]

features = {
    "auth": ["login"],
    "chat": ["query_submitted"],
    "summarize": ["summary_generated"],
    "rag": ["rag_search"],
    "agent": ["agent_run"]
}

countries = ["Canada", "USA", "India"]
platforms = ["web", "mobile", "api"]

events = []

start_time = datetime.now() - timedelta(days=7)

for i in range(NUM_EVENTS):

    feature = random.choice(list(features.keys()))
    event_name = random.choice(features[feature])

    events.append({
        "event_id": f"evt_{i+1}",
        "event_timestamp": (
            start_time +
            timedelta(minutes=random.randint(0, 10000))
        ),
        "user_id": random.choice(users),
        "session_id": f"sess_{random.randint(1,50)}",
        "event_name": event_name,
        "feature_name": feature,
        "platform": random.choice(platforms),
        "country": random.choice(countries),
        "metadata": "{}"
    })

df = pd.DataFrame(events)

df.to_csv("data/events.csv", index=False)

print(f"Generated {len(df)} events")