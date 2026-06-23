# AI Product Analytics Platform

An end-to-end AI Product Analytics Platform built using **Google Cloud Platform (GCP)**, **BigQuery**, **Apache Airflow**, **Looker Studio**, and **Vertex AI Gemini**.

This project simulates a modern SaaS/AI product analytics stack, covering the complete lifecycle from event generation and ingestion to analytics, dashboards, and AI-powered natural language querying.

---

# Project Overview

Most analytics learning focuses on individual technologies:

* BigQuery
* ETL Pipelines
* Airflow
* Data Warehousing
* Product Analytics
* Dashboards

This project combines all of them into a single integrated platform.

The system simulates an AI application generating user events and demonstrates how organizations collect, process, analyze, visualize, and query that data using AI.

---

# Architecture

```text
Users
   ↓
AI Application
   ↓
Usage Events
   ↓
CSV Event Files
   ↓
Python ETL Pipeline
   ↓
BigQuery Raw Layer
   ↓
Airflow Orchestration
   ↓
Analytics Data Model
   ↓
Product Analytics SQL
   ↓
Looker Studio Dashboard
   ↓
Vertex AI Analytics Copilot
```

---

# Technology Stack

## Cloud

* Google Cloud Platform (GCP)
* BigQuery
* Vertex AI Gemini
* Cloud IAM

## Data Engineering

* Python
* Pandas
* BigQuery Client SDK
* ETL Pipelines

## Orchestration

* Apache Airflow

## Analytics Engineering

* SQL
* Star Schema Modeling
* Fact & Dimension Tables

## Business Intelligence

* Looker Studio

## Generative AI

* Vertex AI Gemini
* Natural Language to SQL
* AI Business Summaries

---

# Project Structure

```text
week4-ai-analytics-platform/

├── analytics/
│   ├── dau.sql
│   ├── mau.sql
│   ├── retention.sql
│   ├── feature_usage.sql
│   ├── funnel_analysis.sql
│   ├── feature_adoption.sql
│   ├── power_users.sql
│   ├── session_analytics.sql
│   └── agent_usage.sql
│
├── data/
│   └── events.csv
│
├── etl/
│   ├── generate_events.py
│   └── load_events.py
│
├── dag/
│   └── analytics_pipeline.py
│
├── sql/
│   ├── create_raw_events.sql
│   ├── create_fact_usage.sql
│   ├── create_dim_user.sql
│   └── create_dim_session.sql
│
├── analytics_copilot/
│   ├── app.py
│   ├── prompts.py
│   ├── schema.py
│   ├── sql_executor.py
│   ├── sql_validator.py
│   └── summarizer.py
│
└── README.md
```

---

# Data Pipeline

## Step 1: Event Generation

A simulated AI application generates events such as:

```text
login
query_submitted
rag_search
agent_run
summary_generated
```

Example event:

```json
{
  "event_id": "evt_001",
  "user_id": "user_12",
  "event_name": "agent_run",
  "feature_name": "agent",
  "platform": "web",
  "country": "Canada"
}
```

Generated events are stored in:

```text
data/events.csv
```

---

## Step 2: ETL Pipeline

The ETL process:

1. Reads events.csv
2. Validates data
3. Loads records into BigQuery

Target table:

```text
analytics.raw_events
```

---

## Step 3: Airflow Orchestration

Airflow automates:

```text
Generate Events
       ↓
Load Into BigQuery
       ↓
Execute Daily Pipeline
```

DAG:

```text
analytics_pipeline
```

Key concepts learned:

* DAGs
* Scheduling
* Task Dependencies
* Pipeline Automation

---

# Data Warehouse Design

## Raw Layer

### raw_events

Stores application event data.

Columns:

```text
event_id
event_timestamp
user_id
session_id
event_name
feature_name
platform
country
```

---

# Analytics Layer

## fact_usage

Stores usage activity.

Grain:

```text
One Row = One Event
```

---

## dim_user

Stores user attributes.

Grain:

```text
One Row = One User
```

---

## dim_session

Stores session information.

Grain:

```text
One Row = One Session
```

---

# Star Schema

```text
              dim_user
                  |
                  |
                  |
dim_session --- fact_usage
```

---

# Product Analytics KPIs

The platform calculates:

## DAU

Daily Active Users

```sql
COUNT(DISTINCT user_id)
```

---

## MAU

Monthly Active Users

```sql
COUNT(DISTINCT user_id)
```

grouped by month.

---

## Retention

Measures repeat engagement.

---

## Feature Usage

Tracks feature popularity.

Examples:

```text
Chat
RAG
Summarize
Agent
```

---

# Advanced Product Analytics

Inspired by:

* Amplitude
* Mixpanel
* Heap
* PostHog

---

## Funnel Analysis

Example:

```text
Login
 ↓
Query
 ↓
RAG Search
 ↓
Agent Run
```

Measures user drop-off across workflow stages.

---

## Feature Adoption

Calculates:

```text
Users Using Feature
-------------------
Total Users
```

for each capability.

---

## Power Users

Identifies highly engaged users.

---

## Session Analytics

Measures events per session.

---

## Agent Analytics

Tracks AI agent adoption and growth.

---

# Dashboarding

Looker Studio provides:

## Executive Summary

* Total Events
* Total Users
* Total Sessions
* Features Used

## Feature Analytics

Feature usage trends.

## Funnel Analytics

Conversion analysis.

## User Analytics

Power user reporting.

## Agent Analytics

Agent adoption tracking.

---

# AI Analytics Copilot

The final layer introduces conversational analytics.

Users ask questions in natural language:

```text
How many users do we have?

Which feature is most used?

Who are our most active users?

How many users used agents?
```

---

# AI Analytics Architecture

```text
User Question
      ↓
Vertex AI Gemini
      ↓
SQL Generation
      ↓
SQL Validation
      ↓
BigQuery
      ↓
Results
      ↓
Gemini Summary
```

---

# Example Workflow

User asks:

```text
Which feature is most used?
```

Gemini generates:

```sql
SELECT
    feature_name,
    COUNT(*) AS usage
FROM analytics.fact_usage
GROUP BY feature_name
ORDER BY usage DESC
```

BigQuery executes query.

Gemini summarizes results:

```text
Chat is currently the most utilized feature,
followed by RAG. Agent adoption remains lower,
suggesting an opportunity to improve discovery
and onboarding.
```

---

# Security Controls

The AI Copilot includes:

## Schema Grounding

Prevents hallucinated tables and columns.

## SQL Validation

Blocks:

```text
DROP
DELETE
UPDATE
INSERT
ALTER
TRUNCATE
```

Ensuring read-only analytics access.

---

# Key Skills Demonstrated

## Data Engineering

* ETL Pipelines
* BigQuery
* Data Ingestion
* Data Validation

## Analytics Engineering

* Star Schema
* Fact Tables
* Dimension Tables
* Data Modeling

## Product Analytics

* DAU
* MAU
* Retention
* Funnels
* Adoption
* Power Users

## Business Intelligence

* Looker Studio
* Dashboard Design
* KPI Reporting

## Generative AI

* Vertex AI Gemini
* Prompt Engineering
* Natural Language to SQL
* AI Summarization

---

# Future Enhancements

Potential next steps:

* Cloud Run Deployment
* FastAPI API Layer
* Real-Time Event Streaming (Kafka / PubSub)
* Cohort Analysis
* User Journey Analytics
* Automated Chart Generation
* Multi-Agent Analytics Workflows
* Natural Language Dashboard Creation
