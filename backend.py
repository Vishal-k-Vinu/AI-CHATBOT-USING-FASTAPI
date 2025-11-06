# Setup pydantic models 
from pydantic import BaseModel
from typing import List
from ai_agent import get_response_from_agent

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool 

# Setup AI Agent from frontend request

from fastapi import FastAPI
app = FastAPI(title="AI Agent")

@app.post("/chat")
def chat_endpoint(request: RequestState):
    llm_id = request.model_name
    llm_provider = request.model_provider
    system_prompt = request.system_prompt
    query = request.messages
    allowed_search = request.allow_search
    response = get_response_from_agent(
        llm_id,
        llm_provider,
        allowed_search,
        query,
        system_prompt
    )
    return {"response": response}

# Run app using: uvicorn backend:app --reload

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)