
"""Browser-based RAG demo.
Start locally with: streamlit run app.py
"""

import os
import hmac
import streamlit as st
from openai import OpenAI


# --------------------------------------------------
# 1. APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Travel Policy Assistant",
    page_icon="✈️"
)

st.title("✈️ Saran LLC Corporate Travel Policy Assistant")

st.caption(
    "Demo powered by OpenAI Responses API and File Search "
    "- Developed by Saran Shanmugam"
)


def get_config(name):
    """Read configuration from Streamlit Secrets or environment."""
    try:
        value = st.secrets.get(name)
        if value:
            return value
    except Exception:
        pass

    return os.getenv(name)


api_key = get_config("OPENAI_API_KEY")
vector_store_id = get_config("VECTOR_STORE_ID")
admin_password = get_config("ADMIN_PASSWORD")

if not api_key or not vector_store_id:
    st.error(
        "Configuration missing. Set OPENAI_API_KEY and "
        "VECTOR_STORE_ID in your environment or Streamlit Secrets."
    )
    st.stop()

client = OpenAI(api_key=api_key)


# --------------------------------------------------
# 2. ADMIN DOCUMENT MANAGEMENT
# --------------------------------------------------

with st.sidebar.expander("Administrator - Manage Policies"):

    if not admin_password:
        st.warning(
            "Document management is disabled. "
            "Configure ADMIN_PASSWORD in Streamlit Secrets."
        )

    else:
        entered_password = st.text_input(
            "Administrator Password",
            type="password"
        )

        authenticated = (
            entered_password
            and hmac.compare_digest(
                entered_password,
                admin_password
            )
        )

        if authenticated:

            st.success("Administrator authenticated")

            st.subheader("Upload Policy Document")

            uploaded_file = st.file_uploader(
                "Select a policy document",
                type=["pdf", "docx", "txt"]
            )

            if uploaded_file and st.button(
                "Upload to OpenAI Vector Store"
            ):

                with st.spinner("Uploading and indexing document..."):

                    try:
                        uploaded_file.seek(0)

                        result = (
                            client.vector_stores.files.upload_and_poll(
                                vector_store_id=vector_store_id,
                                file=uploaded_file
                            )
                        )

                        if result.status == "completed":
                            st.success(
                                "Document uploaded and indexed successfully!"
                            )
                            st.write("File ID:", result.id)
                            st.rerun()

                        else:
                            st.error(
                                f"Indexing status: {result.status}"
                            )

                            if result.last_error:
                                st.write(result.last_error)

                    except Exception as e:
                        st.error(f"Upload failed: {e}")

            st.divider()

            st.subheader("Existing Policy Documents")

            try:
                vector_files = client.vector_stores.files.list(
                    vector_store_id=vector_store_id,
                    limit=100
                )

                if not vector_files.data:
                    st.info("No documents found.")

                for vector_file in vector_files.data:

                    try:
                        file_info = client.files.retrieve(
                            vector_file.id
                        )
                        filename = file_info.filename

                    except Exception:
                        filename = vector_file.id

                    with st.container(border=True):

                        st.write(f"**{filename}**")

                        st.caption(
                            f"Status: {vector_file.status}"
                        )

                        st.caption(
                            f"File ID: {vector_file.id}"
                        )

                        if st.button(
                            "Remove from Vector Store",
                            key=f"remove_{vector_file.id}"
                        ):

                            try:
                                client.vector_stores.files.delete(
                                    vector_store_id=vector_store_id,
                                    file_id=vector_file.id
                                )

                                st.success(
                                    f"{filename} removed from Vector Store."
                                )

                                st.rerun()

                            except Exception as e:
                                st.error(f"Removal failed: {e}")

            except Exception as e:
                st.error(f"Unable to retrieve documents: {e}")

        elif entered_password:
            st.error("Incorrect administrator password.")


# --------------------------------------------------
# 3. RAG INSTRUCTIONS
# --------------------------------------------------

instructions = """
You are a corporate travel policy assistant.

Answer using only the indexed travel policy.

If the policy does not contain the answer, say it is not specified.

Do not invent policy rules. Keep answers concise.
"""


# --------------------------------------------------
# 4. CHAT HISTORY
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# 5. RAG QUESTION AND ANSWER
# --------------------------------------------------

question = st.chat_input(
    "Ask about airfare, hotels, meals, or expenses..."
)

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching the travel policy..."):

            try:

                response = client.responses.create(
                    model="gpt-4.1-mini",
                    instructions=instructions,
                    input=question,
                    tools=[
                        {
                            "type": "file_search",
                            "vector_store_ids": [vector_store_id],
                        }
                    ],
                )

                answer = response.output_text

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as e:

                st.error(f"Unable to process your question: {e}")

