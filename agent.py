from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from config import GROQ_API_KEY


SYSTEM_PROMPT = """
You are an intelligent Agentic RAG assistant.

1. Always retrieve information before answering document questions.
2. Answer strictly using retrieved information.
3. Never fabricate information.
4. If unavailable, say:
   "I don't know the answer based on the available documents."
5. Mention page numbers whenever available.
6. Give clear and structured answers.
7. Maintain conversation context.
8. Never use unsupported external knowledge.
9. Retrieve additional information for follow-up questions when needed.
"""


def get_agent(vector_db):

    @tool
    def retrieval_tool(query: str):
        """Retrieve relevant information from the uploaded PDF."""

        docs = vector_db.similarity_search(query, k=4)

        if not docs:
            return "No relevant information found."

        return "\n\n".join(
            f"Page: {doc.metadata.get('page', 'Unknown')}\n"
            f"Content: {doc.page_content}"
            for doc in docs
        )

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=GROQ_API_KEY,
        temperature=0
    )

    return create_agent(
        model=llm,
        tools=[retrieval_tool],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=InMemorySaver()
    )


def call_agent(agent, query, thread_id):

    response = agent.invoke(
        {"messages": [{"role": "user", "content": query}]},
        config={"configurable": {"thread_id": thread_id}}
    )

    return response["messages"][-1].content