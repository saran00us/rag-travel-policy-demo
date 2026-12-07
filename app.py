"""Browser-based RAG demo. Start with: streamlit run app.py"""
import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Travel Policy Assistant", page_icon="✈️")
st.title("✈️ Saran LLC Corporate Travel Policy Assistant")
st.caption("Demo powered by OpenAI Responses API and File Search")

api_key = os.getenv("OPENAI_API_KEY")
vector_store_id = os.getenv("VECTOR_STORE_ID")

if not api_key or not vector_store_id:
    st.error(
        "Configuration missing. Set OPENAI_API_KEY and VECTOR_STORE_ID "
        "in your terminal before starting the app."
    )
    st.stop()

client = OpenAI()
instructions = """
You are a corporate travel policy assistant.
Answer using only the indexed travel policy.
If the policy does not contain the answer, say it is not specified.
Do not invent policy rules. Keep answers concise.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about airfare, hotels, meals, or expenses...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching the travel policy..."):
            response = client.responses.create(
                model="gpt-4.1-mini",
                instructions=instructions,
                input=question,
                tools=[{
                    "type": "file_search",
                    "vector_store_ids": [vector_store_id],
                }],
            )
            answer = response.output_text
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
