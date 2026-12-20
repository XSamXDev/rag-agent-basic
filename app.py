import streamlit as st
import hashlib
import uuid

from config import *
from backend import process_docs
from agent import get_agent, call_agent


# PAGE CONFIG
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide"
)

# SESSION STATE
defaults = {
    "vector_db": None,
    "agent": None,
    "is_uploaded": False,
    "messages": [],
    "uploaded_file_name": None,
    "uploaded_file_hash": None,
    "thread_id": str(uuid.uuid4())
}

for key, value in defaults.items():
    st.session_state.setdefault(key, value)


# API VALIDATION
if not COHERE_API_KEY or not GROQ_API_KEY:
    st.error("API keys missing. Check your .env file.")
    st.stop()


# HEADER
st.title("🤖 Agentic RAG Assistant")
st.caption("Upload your PDF and chat with its content.")
st.divider()


# SIDEBAR
with st.sidebar:
    st.header("📁 Knowledge Base")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    st.divider()

    st.subheader("📌 Instructions")
    st.write("1. Upload a PDF.")
    st.write("2. Wait for processing.")
    st.write("3. Ask questions.")

    st.divider()

    if st.session_state.is_uploaded:
        st.success("Knowledge base ready!")
        st.caption(st.session_state.uploaded_file_name)
    else:
        st.info("No document uploaded.")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []

        if st.session_state.vector_db:
            st.session_state.agent = get_agent(
                st.session_state.vector_db
            )

        st.session_state.thread_id = str(uuid.uuid4())
        st.rerun()


# PDF PROCESSING
if uploaded_file:

    file_hash = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    if file_hash != st.session_state.uploaded_file_hash:

        with st.spinner("Processing PDF..."):
            try:
                vector_db = process_docs(uploaded_file)
                agent = get_agent(vector_db)

                st.session_state.vector_db = vector_db
                st.session_state.agent = agent
                st.session_state.is_uploaded = True
                st.session_state.uploaded_file_name = uploaded_file.name
                st.session_state.uploaded_file_hash = file_hash
                st.session_state.messages = []
                st.session_state.thread_id = str(uuid.uuid4())

                st.success("PDF uploaded successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"PDF processing failed: {e}")


# CHAT INTERFACE
if (
    st.session_state.is_uploaded
    and st.session_state.agent
):

    st.subheader("💬 Chat with your PDF")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    query = st.chat_input("Ask anything about your PDF...")

    if query:

        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            with st.spinner("Generating answer..."):
                try:
                    answer = call_agent(
                        st.session_state.agent,
                        query,
                        st.session_state.thread_id
                    )

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Agent error: {e}")

else:
    st.info("👈 Upload a PDF from the sidebar to start chatting.")