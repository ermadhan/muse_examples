import os
from openai import OpenAI

url=os.environ["AI_CREDIT_URL"]
key=os.environ["AI_CREDIT_KEY"]

# The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
client = OpenAI(
    base_url=url,
    api_key=key,
)

# Connectivity check: a one-line call that confirms the key and endpoint work.
ping = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Reply with the single word: ready"}],
)
print(ping.choices[0].message.content)

import json


def get_weather(city):
    """A real tool would call a weather service; here we return a canned value."""
    readings = {"Paris": "18°C", "Tokyo": "24°C", "Nairobi": "26°C"}
    return readings.get(city, "unknown")


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current temperature for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, such as Paris.",
                    }
                },
                "required": ["city"],
            },
        },
    }
]

messages = [{"role": "user", "content": "What's the temperature in Paris right now?"}]
response = client.chat.completions.create(
    model="muse-spark-1.3", messages=messages, tools=tools
)
choice = response.choices[0]
print("finish_reason:", choice.finish_reason)
for tc in choice.message.tool_calls or []:
    print(f"  wants: {tc.function.name}({tc.function.arguments})")

from openai import BadRequestError

tool_call = choice.message.tool_calls[0]
result = get_weather(json.loads(tool_call.function.arguments)["city"])

# Wrong: send the tool result without first replaying the assistant tool_calls message
try:
    client.chat.completions.create(
        model="muse-spark-1.3",
        messages=[
            {"role": "user", "content": "What's the temperature in Paris right now?"},
            {"role": "tool", "tool_call_id": tool_call.id, "content": result},
        ],
        tools=tools,
    )
except BadRequestError as exc:
    print("HTTP 400:", str(exc)[:200])


messages.append(choice.message)  # the assistant message that holds tool_calls
messages.append({"role": "tool", "tool_call_id": tool_call.id, "content": result})

final = client.chat.completions.create(
    model="muse-spark-1.3", messages=messages, tools=tools
)
print(final.choices[0].message.content)


messages = [
    {
        "role": "user",
        "content": "Compare the temperature in Tokyo and Nairobi, then say which is warmer.",
    }
]

for _ in range(5):
    response = client.chat.completions.create(
        model="muse-spark-1.3", messages=messages, tools=tools
    )
    message = response.choices[0].message
    if not message.tool_calls:
        print("Answer:", message.content)
        break
    cities = [json.loads(tc.function.arguments)["city"] for tc in message.tool_calls]
    print("Tool calls this turn:", cities)
    messages.append(message)
    for tc in message.tool_calls:
        city = json.loads(tc.function.arguments)["city"]
        messages.append(
            {"role": "tool", "tool_call_id": tc.id, "content": get_weather(city)}
        )