import vertexai

from vertexai.generative_models import GenerativeModel

from prompts import SYSTEM_PROMPT
from schema import SCHEMA
from sql_executor import run_query
from sql_validator import validate_sql
from summarizer import summarize

# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ID = "analytics-gcp-500020"
LOCATION = "us-central1"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION
)

model = GenerativeModel("gemini-2.5-pro")

# --------------------------------------------------
# User Question
# --------------------------------------------------

question = input(
    "\nAsk Analytics Question: "
)

# --------------------------------------------------
# Prompt Construction
# --------------------------------------------------

prompt = f"""
{SYSTEM_PROMPT}

Warehouse Schema:

{SCHEMA}

Question:

{question}

Generate ONLY valid BigQuery SQL.
Return SQL only.
"""

# --------------------------------------------------
# SQL Generation
# --------------------------------------------------

response = model.generate_content(prompt)

sql = response.text.strip()

# Remove markdown formatting if Gemini returns it

sql = sql.replace("```sql", "")
sql = sql.replace("```", "")
sql = sql.strip()

print("\n" + "=" * 60)
print("GENERATED SQL")
print("=" * 60)
print(sql)

# --------------------------------------------------
# Validation
# --------------------------------------------------

if not validate_sql(sql):

    print("\nSQL Validation Failed")
    exit()

# --------------------------------------------------
# Execute SQL
# --------------------------------------------------

results = run_query(sql)

print("\n" + "=" * 60)
print("QUERY RESULTS")
print("=" * 60)

for row in results:
    print(row)

# --------------------------------------------------
# Business Summary
# --------------------------------------------------

summary = summarize(
    question=question,
    results=results
)

print("\n" + "=" * 60)
print("BUSINESS SUMMARY")
print("=" * 60)

print(summary)