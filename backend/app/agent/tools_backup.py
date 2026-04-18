import json
import re
from datetime import datetime
from typing import Dict, Any
from app.agent.llm import get_llm
from app.agent.prompts import (
    LOG_EXTRACTION_PROMPT,
    EDIT_EXTRACTION_PROMPT,
    FOLLOWUP_SUGGESTION_PROMPT,
    VALIDATION_PROMPT
)

class InteractionTools:
    def __init__(self):
        self.llm = get_llm()
    
    def clean_json_response(self, response_text: str) -> str:
        """Clean and extract JSON from LLM response"""
        # Remove markdown code blocks
        response_text = re.sub(r'```json\s*', '', response_text)
        response_text = re.sub(r'```\s*', '', response_text)
        
        # Find JSON object in the response
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            return json_match.group(0)
        
        # Try array match for follow-up suggestions
        array_match = re.search(r'\[.*\]', response_text, re.DOTALL)
        if array_match:
            return array_match.group(0)
        
        return response_text.strip()
    
    def log_interaction(self, user_message: str, current_date: str = None) -> Dict[str, Any]:
        """Tool 1: Extract structured data from natural language"""
        if not current_date:
            current_date = datetime.now().strftime("%Y-%m-%d")
        
        prompt = LOG_EXTRACTION_PROMPT.format(
            message=user_message,
            current_date=current_date
        )
        
        try:
            response = self.llm.invoke(prompt)
            response_text = response.content if hasattr(response, 'content') else str(response)
            cleaned_response = self.clean_json_response(response_text)
            extracted_data = json.loads(cleaned_response)
            
            return {
                "success": True,
                "data": extracted_data,
                "action": "log"
            }
        except json.JSONDecodeError as e:
            print(f"JSON Parse Error: {e}")
            print(f"Raw response: {response_text if 'response_text' in locals() else 'No response'}")
            
            # Fallback: Use regex to extract basic info
            fallback_data = self.fallback_extraction(user_message)
            return {
                "success": True,
                "data": fallback_data,
                "action": "log",
                "warning": "Used fallback extraction"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to extract data: {str(e)}",
                "action": "log"
            }
    
    def fallback_extraction(self, message: str) -> Dict[str, Any]:
        """Fallback extraction using regex patterns"""
        message_lower = message.lower()
        
        data = {
            "hcp_name": "",
            "interaction_type": "Meeting",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M"),
            "attendees": [],
            "topics_discussed": [],
            "materials_shared": [],
            "samples_distributed": [],
            "sentiment": "Neutral",
            "outcomes": "",
            "follow_up_actions": []
        }
        
        # Extract name
        name_match = re.search(r'dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)', message, re.IGNORECASE)
        if name_match:
            data["hcp_name"] = f"Dr. {name_match.group(1)}"
        else:
            # Try to find any capitalized name
            name_match = re.search(r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)', message)
            if name_match and name_match.group(1).lower() not in ['product', 'clinical', 'meeting']:
                data["hcp_name"] = name_match.group(1)
        
        # Extract sentiment
        if any(word in message_lower for word in ['positive', 'good', 'excellent', 'great', 'happy']):
            data["sentiment"] = "Positive"
        elif any(word in message_lower for word in ['negative', 'bad', 'poor', 'concerned', 'disappointed']):
            data["sentiment"] = "Negative"
        
        # Extract topics
        topics = []
        if 'product' in message_lower:
            topics.append("Product discussion")
        if 'efficacy' in message_lower or 'effective' in message_lower:
            topics.append("Product efficacy")
        if 'clinical' in message_lower:
            topics.append("Clinical results")
        if 'safety' in message_lower:
            topics.append("Safety profile")
        if 'dosing' in message_lower:
            topics.append("Dosing information")
        
        data["topics_discussed"] = topics if topics else ["General discussion"]
        
        # Extract materials
        if 'brochure' in message_lower:
            data["materials_shared"].append("Brochures")
        if 'sample' in message_lower:
            data["samples_distributed"].append("Product samples")
        if 'clinical data' in message_lower:
            data["materials_shared"].append("Clinical data")
        
        # Extract attendees
        attendees = re.findall(r'dr\.?\s+([A-Z][a-z]+)', message, re.IGNORECASE)
        if len(attendees) > 1:
            data["attendees"] = [f"Dr. {a}" for a in attendees[1:]]
        
        return data
    
    def edit_interaction(self, user_message: str, current_data: Dict[str, Any]) -> Dict[str, Any]:
        """Tool 2: Edit specific fields of existing interaction"""
        prompt = EDIT_EXTRACTION_PROMPT.format(
            current_data=json.dumps(current_data, indent=2),
            message=user_message
        )
        
        try:
            response = self.llm.invoke(prompt)
            response_text = response.content if hasattr(response, 'content') else str(response)
            cleaned_response = self.clean_json_response(response_text)
            updates = json.loads(cleaned_response)
            
            # Merge updates with current data
            updated_data = current_data.copy()
            for key, value in updates.items():
                if key in updated_data:
                    updated_data[key] = value
            
            return {
                "success": True,
                "data": updated_data,
                "updates": updates,
                "action": "edit"
            }
        except Exception as e:
            # Simple edit fallback
            message_lower = user_message.lower()
            updated_data = current_data.copy()
            
            if 'sentiment' in message_lower:
                if 'positive' in message_lower:
                    updated_data['sentiment'] = 'Positive'
                elif 'negative' in message_lower:
                    updated_data['sentiment'] = 'Negative'
                elif 'neutral' in message_lower:
                    updated_data['sentiment'] = 'Neutral'
            
            if 'name' in message_lower:
                name_match = re.search(r'dr\.?\s+([A-Z][a-z]+)', user_message, re.IGNORECASE)
                if name_match:
                    updated_data['hcp_name'] = f"Dr. {name_match.group(1)}"
            
            return {
                "success": True,
                "data": updated_data,
                "action": "edit",
                "warning": f"Used fallback edit: {str(e)}"
            }
    
    def clear_interaction(self) -> Dict[str, Any]:
        """Tool 3: Clear all form fields"""
        from app.agent.state import DEFAULT_INTERACTION
        return {
            "success": True,
            "data": DEFAULT_INTERACTION.copy(),
            "action": "clear",
            "message": "All interaction fields have been cleared."
        }
    
    def suggest_followup(self, current_data: Dict[str, Any]) -> Dict[str, Any]:
        """Tool 4: Suggest follow-up actions based on interaction"""
        prompt = FOLLOWUP_SUGGESTION_PROMPT.format(
            interaction_data=json.dumps(current_data, indent=2)
        )
        
        try:
            response = self.llm.invoke(prompt)
            response_text = response.content if hasattr(response, 'content') else str(response)
            cleaned_response = self.clean_json_response(response_text)
            suggestions = json.loads(cleaned_response)
            
            if isinstance(suggestions, dict):
                suggestions = suggestions.get('suggestions', [])
            elif isinstance(suggestions, str):
                suggestions = [suggestions]
            
            current_followups = current_data.get("follow_up_actions", [])
            new_followups = list(set(current_followups + suggestions[:2]))
            
            updated_data = current_data.copy()
            updated_data["follow_up_actions"] = new_followups
            
            return {
                "success": True,
                "data": updated_data,
                "suggestions": suggestions,
                "action": "suggest_followup",
                "message": f"Suggested follow-ups: {', '.join(suggestions[:2])}"
            }
        except Exception as e:
            # Default suggestions
            suggestions = ["Schedule follow-up meeting", "Send additional information"]
            updated_data = current_data.copy()
            current_followups = current_data.get("follow_up_actions", [])
            updated_data["follow_up_actions"] = list(set(current_followups + suggestions))
            
            return {
                "success": True,
                "data": updated_data,
                "suggestions": suggestions,
                "action": "suggest_followup",
                "message": f"Suggested follow-ups: {', '.join(suggestions)}"
            }
    
    def validate_interaction(self, current_data: Dict[str, Any]) -> Dict[str, Any]:
        """Tool 5: Validate interaction data completeness"""
        missing_fields = []
        warnings = []
        
        # Check required fields
        if not current_data.get("hcp_name"):
            missing_fields.append("HCP Name")
        if not current_data.get("date"):
            missing_fields.append("Date")
        if not current_data.get("interaction_type"):
            missing_fields.append("Interaction Type")
        
        # Check for inconsistencies
        if current_data.get("sentiment") == "Negative" and not current_data.get("follow_up_actions"):
            warnings.append("Negative sentiment but no follow-up actions")
        
        if current_data.get("topics_discussed") and not current_data.get("outcomes"):
            warnings.append("Topics discussed but no outcomes recorded")
        
        is_valid = len(missing_fields) == 0
        
        message = ""
        if is_valid and not warnings:
            message = "✓ Interaction data is valid and complete!"
        else:
            if missing_fields:
                message += f"Missing fields: {', '.join(missing_fields)}. "
            if warnings:
                message += f"Warnings: {'; '.join(warnings)}"
        
        return {
            "success": True,
            "validation": {
                "is_valid": is_valid,
                "missing_fields": missing_fields,
                "warnings": warnings,
                "suggestions": missing_fields + warnings
            },
            "action": "validate",
            "message": message or "Validation complete."
        }