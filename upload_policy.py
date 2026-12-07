"""Create a Vector Store and upload the sample travel policy PDF."""
import os
from pathlib import Path
from openai import OpenAI

if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Set OPENAI_API_KEY before running this script.")

client = OpenAI()
pdf_path = Path(__file__).with_name("travel_policy.pdf")

if not pdf_path.exists():
    raise SystemExit(f"PDF not found: {pdf_path}")

vector_store = client.vector_stores.create(name="Corporate Travel Policy Demo")

with pdf_path.open("rb") as pdf:
    client.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store.id,
        file=pdf,
    )

print("\nPolicy uploaded and indexed.")
print(f"VECTOR_STORE_ID={vector_store.id}")
print("\nSave this ID. Set it as an environment variable before running app.py.")
