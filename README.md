# Corporate Travel Policy RAG Demo

A small runnable example using the OpenAI Responses API and the hosted File Search tool.

## Files

- `travel_policy.pdf` — fictional sample policy to upload and search.
- `upload_policy.py` — creates a Vector Store and uploads/indexes the PDF.
- `ask_policy.py` — command-line question/answer demo.
- `app.py` — optional browser-based chatbot using Streamlit.
- `requirements.txt` — Python dependencies.

## Requirements

- Python 3.10 or newer
- An OpenAI API key with API access/billing enabled
- Internet connection

ChatGPT subscriptions and API billing are separate.

## 1. Create and activate a virtual environment (macOS/Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Set your API key

```bash
export OPENAI_API_KEY="your_api_key_here"
```

Keep the key private. Do not put it in source code or commit it to Git.

## 3. Upload and index the policy

```bash
python upload_policy.py
```

The script prints a Vector Store ID, for example `vs_...`.

Copy it and set it in your terminal:

```bash
export VECTOR_STORE_ID="vs_your_actual_id"
```

The Vector Store is hosted by OpenAI. The PDF is uploaded to it and indexed for File Search.

## 4A. Run the command-line demo

```bash
python ask_policy.py
```

Try:
- Can I book business class for a 10-hour international flight?
- What is the hotel reimbursement limit?
- I am traveling for four days. What is my meal allowance?
- Can I claim alcohol expenses?
- What is the company's personal laptop purchasing policy?

Type `quit` to exit.

## 4B. Run the browser chatbot (optional)

In the same terminal, with the environment variables set:

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Notes

- The sample policy is fictional; replace it with an approved policy before any real use.
- The demo uses `gpt-4.1-mini`. If that model is unavailable to your API project, choose a model available to your account.
- The example keeps the implementation deliberately simple. It does not implement employee authentication, document-level authorization, production logging, or formal answer evaluation.
- File Search is managed by OpenAI; this demo does not build its own embedding or vector-search pipeline.
