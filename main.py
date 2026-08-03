from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage
from agent import agent_app

app = FastAPI(
    title="Enterprise Agentic AI Engine",
    description="A multi-agent production API powered by LangGraph, FastAPI, and Tool Orchestration.",
    version="1.0.0"
)

# Define Pydantic schema for request validation
class ChatRequest(BaseModel):
    user_id: str = Field(..., example="user_123")
    query: str = Field(..., example="What is our company refund policy?")

class ChatResponse(BaseModel):
    user_id: str
    response: str

@app.get("/")
def health_check():
    return {"status": "ok", "service": "Enterprise Agentic AI Engine"}

@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Pass input into LangGraph state graph
        inputs = {"messages": [HumanMessage(content=request.query)]}
        result = await agent_app.ainvoke(inputs)
        
        # Extract the final message content from graph state
        final_answer = result["messages"][-1].content
        return ChatResponse(user_id=request.user_id, response=final_answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
