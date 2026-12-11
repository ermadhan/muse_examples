import os

from openai import OpenAI
url=os.environ["AI_CREDIT_URL"]
key=os.environ["AI_CREDIT_KEY"]

# The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
client = OpenAI(
    base_url=url,
    api_key=key,
)

prompt = "Suggest a name for a Python logging library."

for temp in (0.2, 1.5):
    response = client.chat.completions.create(
        model="muse-spark-1.3",
        messages=[{"role": "user", "content": prompt}],
        temperature=temp,
    )
    print(f"temperature={temp}: {response.choices[0].message.content}")