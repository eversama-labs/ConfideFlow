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

from openai import AsyncOpenAI

from app.config import settings


client = AsyncOpenAI(
    api_key=settings.moonshot_api_key,
    base_url=settings.moonshot_base_url,
)


MODEL = "kimi-k3"


async def get_completion(messages, model, tools=None, **kwargs):
    completion = await client.chat.completions.create(
        model=model or MODEL,
        messages=messages,
        tools=tools,
        reasoning_effort="low",
    )
    return completion
