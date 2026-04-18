from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from app.agent.graph import run_agent
from app.services.interaction_service import InteractionService

router = APIRouter()
interaction_service = InteractionService()

class ChatRequest(BaseModel):
    message: str
    current_interaction: Dict[str, Any] = None

class ChatResponse(BaseModel):
    message: str
    updated_interaction: Dict[str, Any]
    action: str
    success: bool

@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    try:
        # Run LangGraph agent (synchronous)
        result = run_agent(
            user_message=request.message,
            current_state=request.current_interaction or {}
        )
        
        # Save to database if interaction is complete
        if result.get("saved_to_db"):
            interaction_service.create_or_update(result["updated_interaction"])
        
        return ChatResponse(
            message=result.get("agent_response", "Interaction logged successfully!"),
            updated_interaction=result["updated_interaction"],
            action=result.get("action", "log"),
            success=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))