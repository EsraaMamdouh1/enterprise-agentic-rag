# 🤖 Enterprise Agentic AI Engine

A production-ready, multi-agent AI service built with **LangGraph**, **FastAPI**, **Pydantic**, and **Docker**.

This application demonstrates dynamic query routing between unstructured document search (RAG) and structured relational data lookup (SQL) using tool calling.

---

## 🚀 Key Features
* **Multi-Agent Orchestration**: Stateful graph routing powered by `LangGraph` to decide tool usage dynamically.
* **Dual Tool Integration**:
  * **Vector RAG Tool**: Search over enterprise policy documents.
  * **SQL Analytics Tool**: Structured database queries for business metrics.
* **FastAPI Microservice**: Async REST endpoint (`/api/v1/chat`) with Pydantic request validation and interactive Swagger UI documentation.
* **Containerized Deployment**: Ready-to-deploy Docker image for microservice architectures.

---

## 🏗️ Architecture Flow

```text
[ User Request ] 
       │
       ▼
 [ FastAPI App ] (Pydantic Input Validation)
       │
       ▼
  [ LangGraph ] ──(Evaluates Input)──► [ Tool Selection ]
       │                                     │
       │                                ┌────┴────┐
       │                                ▼         ▼
       │                            [ RAG Tool ] [ SQL Tool ]
       │                                │         │
       └──────────◄─────────────────────┴─────────┘
       │
       ▼
[ Final Response ]


