import os
from openai import OpenAI



def process_incoming_message(message):
    # Implement your message processing logic here
    return f"Processed message: {message}"

client = OpenAI(
    api_key=os.environ["MOONSHOT_API_KEY"],
    base_url="https://api.moonshot.ai/v1",
)


print("Key loaded:", bool(os.environ.get("MOONSHOT_API_KEY")))


completion = client.chat.completions.create(
    model="kimi-k3",
    reasoning_effort="low",
    messages=[{"role": "user", "content": "Introduce Kimi K3 in one sentence."}],
)

print(completion.choices[0].message.content)