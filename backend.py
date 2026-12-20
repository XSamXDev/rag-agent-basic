import os
import tempfile

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_cohere import CohereEmbeddings
from langchain_pymupdf_layout import PyMuPDFLayoutLoader
from langchain_core.vectorstores import InMemoryVectorStore

from config import COHERE_API_KEY


def process_docs(uploaded_file):
    path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
            f.write(uploaded_file.getvalue())
            path = f.name

        docs = PyMuPDFLayoutLoader(path).load()

        if not docs:
            raise ValueError("No readable content found.")

        chunks = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        ).split_documents(docs)

        if not chunks:
            raise ValueError("Unable to create document chunks.")

        embeddings = CohereEmbeddings(
            model="embed-v4.0",
            cohere_api_key=COHERE_API_KEY
        )

        return InMemoryVectorStore.from_documents(
            documents=chunks,
            embedding=embeddings
        )

    finally:
        if path and os.path.exists(path):
            os.remove(path)