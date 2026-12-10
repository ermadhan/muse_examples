import os

from openai import OpenAI

# The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
client = OpenAI(
    base_url=os.environ["AI_CREDIT_URL"],
    api_key=os.environ["AI_CREDIT_KEY"],
)

response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Hello, world!"}],
)

print(response.choices[0].message.content)