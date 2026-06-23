import vertexai

from vertexai.generative_models import GenerativeModel

PROJECT_ID = "analytics-gcp-500020"
LOCATION = "us-central1"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION
)

model = GenerativeModel("gemini-2.5-pro")


def summarize(question, results):

    prompt = f"""
You are a Product Analytics expert.

Question:
{question}

Results:
{results}

Provide:

1. Key finding
2. Business interpretation
3. Recommended action

Keep answer under 150 words.
"""

    response = model.generate_content(prompt)

    return response.text