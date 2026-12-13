""" How to talk to MoonShot

   • agent/client.py — the transport layer
       • Owns exactly one thing: how to
         talk to Moonshot.
       • It knows the API key, base URL,
         and the shape of an
         OpenAI-compatible
         request/response.
       • It should expose a simple
         function something like
         get_completion(messages,
         model="...", **kwargs) that
         returns the LLM’s message
         content.
       • It must not know about FastAPI,
         chat history, guardrails, or
         crisis detection.
"""

import os
from openai import OpenAI


client = OpenAI(
    api_key=os.environ["MOONSHOT_API_KEY"],
    base_url="https://api.moonshot.ai/v1",
)


print("Key loaded:", bool(os.environ.get("MOONSHOT_API_KEY")))


MODEL = "kimi-k3"

def get_completion(messages, model, **kwargs):
    completion = client.chat.completions.create(
        model=MODEL,
        reasoning_effort="low",
        messages=[{"role": "user", "content": messages}],
    )
    return completion



print(completion.choices[0].message.content)