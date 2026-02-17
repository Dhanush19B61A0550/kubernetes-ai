def build_prompt(data):

    return f"""
You are a Senior Kubernetes Site Reliability Engineer.

Analyze the Kubernetes failure using the provided information.

-------------------
POD DESCRIPTION:
{data['describe']}

-------------------
CONTAINER LOGS:
{data['logs']}

-------------------
CLUSTER EVENTS:
{data['events']}
-------------------

Provide:

1. Root Cause
2. Explanation in simple words
3. Exact Fix (kubectl or YAML change)
4. Confidence Level (Low/Medium/High)

Keep response concise and practical.
"""
