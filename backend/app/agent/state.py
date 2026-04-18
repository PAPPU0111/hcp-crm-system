from typing import Dict, Any, Optional, List
from typing_extensions import TypedDict

class InteractionState(TypedDict):
    """State for the LangGraph agent"""
    user_message: str
    current_interaction: Dict[str, Any]
    tool_to_use: Optional[str]
    extracted_data: Optional[Dict[str, Any]]
    updated_interaction: Dict[str, Any]
    agent_response: str
    action_completed: bool
    error: Optional[str]

# Default empty interaction
DEFAULT_INTERACTION = {
    "hcp_name": "",
    "interaction_type": "",
    "date": "",
    "time": "",
    "attendees": [],
    "topics_discussed": [],
    "materials_shared": [],
    "samples_distributed": [],
    "sentiment": "",
    "outcomes": "",
    "follow_up_actions": []
}