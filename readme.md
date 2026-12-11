# Muse Examples

Python examples demonstrating how to call the `muse-spark-1.3` model through an OpenAI-compatible endpoint using the official `openai` Python SDK.

## Prerequisites

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Set required environment variables:**

   All examples read the API base URL and key from environment variables and pass them explicitly to `OpenAI(base_url=..., api_key=...)`:

   - `AI_CREDIT_URL` – Base URL of the OpenAI-compatible endpoint
   - `AI_CREDIT_KEY` – API key for authentication

   Example (PowerShell):

   ```powershell
   $env:AI_CREDIT_URL = "https://your-endpoint-url"
   $env:AI_CREDIT_KEY = "your-api-key"
   ```

## Example Files

| File | Description |
| --- | --- |
| [`example1.py`](example1.py) | **Basic Completions & Response Metadata** – Demonstrates initializing the `OpenAI` client, sending simple chat completion requests, running a single-word connectivity check (`ready`), and inspecting `finish_reason` and token `usage` on the response. |
| [`example2.py`](example2.py) | **Developer Role Instructions** – Shows how to include a `"developer"` role message alongside a `"user"` message to constrain response style and length (e.g., answering in a single sentence with no preamble). |
| [`example3.py`](example3.py) | **Sampling Temperature** – Compares outputs for the same prompt at low (`0.2`) and high (`1.5`) `temperature` values to illustrate deterministic vs. more varied responses. |
| [`example4.py`](example4.py) | **Multi-Turn Conversation History** – Contrasts a stateless follow-up request (sent without prior messages) against a stateful conversation where the assistant's previous reply is appended to the `messages` list before sending the follow-up. |
| [`example5.py`](example5.py) | **Retries with Exponential Backoff** – Implements `complete_with_retry`, retrying transient `RateLimitError`, `APITimeoutError`, and `5xx` `APIStatusError` failures with exponential backoff and random jitter while immediately re-raising `4xx` client errors. |

## Running an Example

```bash
python example1.py
```
