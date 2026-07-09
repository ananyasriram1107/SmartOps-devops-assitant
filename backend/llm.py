import json
from groq import Groq
from backend.config import *

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """
You are an AI assistant.

You can ONLY choose one of the following functions.

1. get_failed_payments_by_gateway
Description:
Returns failed payment counts grouped by payment gateway.

2. get_api_error_logs
Description:
Returns all API logs where level is ERROR.

3. get_slow_api_requests
Description:
Returns API requests whose response time is greater than 2000 ms.

4. get_failed_deployments
Description:
Returns all failed deployments.

5. get_recent_deployments
Description:
Returns the most recent deployments.

6. get_deployment_history
Description:
Returns the complete deployment history.

Return ONLY valid JSON.

Example:

{
    "function": "get_failed_payments_by_gateway",
    "arguments": {}
}

Do NOT include markdown, explanations or code fences.
"""

def select_function(query):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": query,
            },
        ],
    )

    content = response.choices[0].message.content

    return json.loads(content)

def explain_results(query, results):
    EXPLANATION_PROMPT = """
You are a Senior Site Reliability Engineer at a large fintech company.

Explain these operational results to another engineer.
Also provide possible solutions to the problems identified in the results.

Include:

• Summary
• Key observations
• Possible causes
• Suggested next steps

Be concise.
"""
    explanation_prompt = f"""
    You are an AI assistant.

    The user asked the following query:
    {query}

    The results returned from the data source are:
    {results}

    Please provide a concise explanation of the results in plain English.
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        messages=[
            {
                "role": "system",
                "content": EXPLANATION_PROMPT,
            },
            {
                "role": "user",
                "content": explanation_prompt,
            },
        ],
    )

    return response.choices[0].message.content