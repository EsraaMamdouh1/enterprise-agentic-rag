import os
from typing import Annotated, TypedDict
from dotenv import load_dotenv

from langchain_core.messages import BaseMessage, SystemMessage
from langchain_core.tools import tool
from langchain_groq import ChatGroq

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

@tool
def search_internal_docs(query: str) -> str:
    """Search internal enterprise documents and policy PDFs using Vector Search (RAG)."""
    docs = {
        "remote_work": "Company policy allows up to 2 days of remote work per week with manager approval.",
        "refund_policy": "Customers are eligible for a full refund within 30 days of purchase.",
        "ai_guidelines": "Employees must not upload sensitive code or proprietary data to unapproved public AI tools."
    }
    for key, content in docs.items():
        if key in query.lower():
            return f"[Vector Store Result]: {content}"
    return f"[Vector Store Result]: Found general documentation matching '{query}'."

@tool
def query_sales_database(query: str) -> str:
    """Query the corporate SQL database for structured sales, revenue, and customer data."""
    return f"[SQL Database Result]: Executed query for '{query}'. Total sales for Q3: $450,000."

tools = [search_internal_docs, query_sales_database]

# Initialize Groq with Llama 3.3
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)
llm_with_tools = llm.bind_tools(tools)

def chatbot_node(state: State):
    sys_prompt = SystemMessage(
        content="You are an Enterprise AI Assistant. Use the provided tools (RAG or SQL) "
                "whenever a user asks about internal documents, policies, or database stats."
    )
    messages = [sys_prompt] + state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot_node)
graph_builder.add_node("tools", ToolNode(tools=tools))

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", tools_condition)
graph_builder.add_edge("tools", "chatbot")

agent_app = graph_builder.compile()
