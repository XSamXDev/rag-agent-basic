# Agentic RAG Assistant

An agentic Retrieval-Augmented Generation (RAG) application that lets you upload a PDF and ask questions about its contents. The Streamlit interface processes the document, stores embeddings in memory, and uses a Groq-powered LangChain agent to retrieve relevant text before generating an answer.

## Features

- Upload and process PDF documents
- Split documents into overlapping text chunks
- Generate embeddings with Cohere
- Store and search document vectors in memory
- Answer questions with a Groq-powered LangChain agent
- Maintain conversation context per upload session
- Include PDF page references when available
- Clear chat history without reprocessing the document

## How It Works

1. A PDF is uploaded through the Streamlit sidebar.
2. `PyMuPDFLayoutLoader` extracts text and layout-aware document content.
3. The text is split into chunks of up to 1,000 characters with a 200-character overlap.
4. Cohere embeddings and `InMemoryVectorStore` create a searchable in-memory knowledge base.
5. The LangChain agent uses a retrieval tool to find the four most relevant chunks for each query.
6. Groq generates an answer, restricted to the retrieved document content.

## Project Structure

```text
rag-agent-basic/
├── app.py          # Streamlit interface and session state
├── agent.py        # Groq LLM, RAG agent, and retrieval tool
├── backend.py      # PDF loading, chunking, embeddings, and vector store
├── config.py       # Environment variable and UI configuration
├── requirements.txt
└── .env.example
```

## Requirements

- Python 3.10 or newer
- A [Cohere API key](https://dashboard.cohere.com/api-keys)
- A [Groq API key](https://console.groq.com/keys)

## Installation

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/XSamXDev/rag-agent-basic.git
   cd rag-agent-basic
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   pip install streamlit python-dotenv
   ```

## Configuration

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Add your API keys:

```dotenv
GROQ_API_KEY=your_groq_api_key
COHERENCE_API_KEY=your_cohere_api_key
```

> The Cohere environment variable is named `COHERENCE_API_KEY` in the current configuration. It is loaded by `config.py` and passed to the Cohere embeddings client.

## Running the Application

Start the Streamlit app from the project root:

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit, upload a PDF, wait for processing, and start asking questions.

## Usage

1. Upload a PDF using the sidebar file uploader.
2. Wait until the app reports that the knowledge base is ready.
3. Enter a question in the chat input.
4. Review the generated answer and any available page references.
5. Use **Clear Chat** to reset the conversation and start a new thread.

Uploading a different PDF replaces the current in-memory knowledge base and resets the chat.

## Models and Services

| Component | Provider / Library | Configuration |
|---|---|---|
| Chat model | Groq | `openai/gpt-oss-20b` |
| Embeddings | Cohere | `embed-v4.0` |
| Agent framework | LangChain | Tool-calling agent |
| Conversation memory | LangGraph | `InMemorySaver` |
| PDF extraction | PyMuPDFLayoutLoader | Reads layout-aware PDF content |
| User interface | Streamlit | Chat-based web interface |

## Limitations

- The vector store is held in memory and is reset when the application restarts.
- PDFs must contain readable text; scanned images require OCR before processing.
- Processing and answer quality depend on API availability and document structure.
- The application answers only from retrieved PDF content and does not use external knowledge.
