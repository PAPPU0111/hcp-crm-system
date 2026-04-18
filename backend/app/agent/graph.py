from typing import Dict, Any
from app.agent.simple_tools import SimpleInteractionTools

# Initialize tools (no LLM needed)
tools = SimpleInteractionTools()

def should_use_tool(user_message: str) -> str:
    """Determine which tool to use based on user message"""
    message = user_message.lower()
    
    if any(word in message for word in ["change", "update", "correct", "modify", "edit"]):
        return "edit"
    if any(word in message for word in ["clear", "reset", "delete all", "remove all"]):
        return "clear"
    if any(word in message for word in ["suggest", "recommend", "follow-up", "next steps"]):
        return "suggest_followup"
    if any(word in message for word in ["validate", "check", "verify", "review"]):
        return "validate"
    return "log"

def run_agent(user_message: str, current_state: Dict[str, Any]) -> Dict[str, Any]:
    """Main function to run the agent"""
    
    current_data = current_state if current_state else {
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
    
    tool_name = should_use_tool(user_message)
    result = None
    
    if tool_name == "log":
        result = tools.log_interaction(user_message)
        if result["success"] and "data" in result:
            updated = current_data.copy()
            for key, value in result["data"].items():
                if value:
                    updated[key] = value
            result["data"] = updated
    
    elif tool_name == "edit":
        result = tools.edit_interaction(user_message, current_data)
    
    elif tool_name == "clear":
        result = tools.clear_interaction()
    
    elif tool_name == "suggest_followup":
        result = tools.suggest_followup(current_data)
    
    elif tool_name == "validate":
        result = tools.validate_interaction(current_data)
    
    if not result:
        result = {"success": False, "error": "Unknown tool", "action": tool_name}
    
    response_messages = {
        "log": "✓ Interaction logged successfully! The form has been updated.",
        "edit": "✓ Interaction updated successfully!",
        "clear": "✓ All fields have been cleared.",
        "suggest_followup": result.get("message", "✓ Follow-up suggestions added."),
        "validate": result.get("message", "✓ Validation complete.")
    }
    
    response = response_messages.get(tool_name, "✓ Action completed successfully!")
    
    if not result["success"]:
        response = f"❌ Error: {result.get('error', 'Unknown error')}"
    
    return {
        "updated_interaction": result.get("data", current_data) if result["success"] else current_data,
        "agent_response": response,
        "action_completed": result["success"],
        "action": tool_name,
        "error": result.get("error"),
        "saved_to_db": tool_name in ["log", "edit"] and result["success"]
    }