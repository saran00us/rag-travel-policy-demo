"""Simple command-line RAG demo using Responses API + File Search - Setup by Saran Shanmugam."""
import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
vector_store_id = os.getenv("VECTOR_STORE_ID")

if not api_key:
    raise SystemExit("OPENAI_API_KEY is not set.")
if not vector_store_id:
    raise SystemExit("VECTOR_STORE_ID is not set.")

client = OpenAI()
instructions = """
You are a corporate travel policy assistant.
Answer using only the indexed travel policy.
If the policy does not contain the answer, say it is not specified.
Do not invent policy rules. Keep answers concise.
"""

print("Travel Policy Assistant — type 'quit' to exit.")
while True:
    question = input("\nYou: ").strip()
    if question.lower() in {"quit", "exit"}:
        break
    if not question:
        continue

    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=instructions,
        input=question,
        tools=[{
            "type": "file_search",
            "vector_store_ids": [vector_store_id],
        }],
    )
    print(f"\nAssistant: {response.output_text}")
