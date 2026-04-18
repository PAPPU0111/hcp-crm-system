from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class InteractionCreate(BaseModel):
    hcp_name: str
    interaction_type: Optional[str] = ""
    date: Optional[str] = ""
    time: Optional[str] = ""
    attendees: Optional[List[str]] = []
    topics_discussed: Optional[List[str]] = []
    materials_shared: Optional[List[str]] = []
    samples_distributed: Optional[List[str]] = []
    sentiment: Optional[str] = ""
    outcomes: Optional[str] = ""
    follow_up_actions: Optional[List[str]] = []

class InteractionResponse(InteractionCreate):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True