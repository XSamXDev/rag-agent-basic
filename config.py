import os
from dotenv import load_dotenv

load_dotenv()

COHERE_API_KEY = os.getenv("COHERENCE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

PAGE_TITLE = "Agentic RAG Assistant"
PAGE_ICON = "🤖"