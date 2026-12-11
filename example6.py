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

stream = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {"role": "user", "content": "List three uses for a hash map, one line each."}
    ],
    stream=True,
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()

stream = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Name two sorting algorithms."}],
    stream=True,
)

text = ""
try:
    for chunk in stream:
        text += chunk.choices[0].delta.content  # fails when delta.content is None
except TypeError as exc:
    print("Crashed mid-stream:", exc)
    print("Collected before the crash:", repr(text))

stream = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Name two sorting algorithms."}],
    stream=True,
)

text = ""
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        text += chunk.choices[0].delta.content

print(text)

stream = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {"role": "user", "content": "Give me a one-sentence tip for code review."}
    ],
    stream=True,
    stream_options={"include_usage": True},
)

text = ""
usage = None
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        text += chunk.choices[0].delta.content
    if chunk.usage:
        usage = chunk.usage

print(text)
print("usage:", usage)

from openai import APIConnectionError, APITimeoutError


def stream_completion(messages, **kwargs):
    """Stream a completion, render deltas live, and return the full text."""
    parts = []
    try:
        stream = client.chat.completions.create(
            model="muse-spark-1.3", messages=messages, stream=True, **kwargs
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                piece = chunk.choices[0].delta.content
                parts.append(piece)
                print(piece, end="", flush=True)
    except (APITimeoutError, APIConnectionError) as exc:
        print(f"\n[stream interrupted: {type(exc).__name__}; keeping partial text]")
    print()
    return "".join(parts)


full = stream_completion(
    [{"role": "user", "content": "In two sentences, why use streaming in a chat UI?"}]
)
print("---")
print("characters streamed:", len(full))