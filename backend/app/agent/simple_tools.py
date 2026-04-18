import re
from datetime import datetime
from typing import Dict, Any

class SimpleInteractionTools:
    def __init__(self):
        pass
    
    def log_interaction(self, user_message: str, current_date: str = None) -> Dict[str, Any]:
        """Extract structured data from natural language"""
        if not current_date:
            current_date = datetime.now().strftime("%Y-%m-%d")
        
        data = self.extract_with_regex(user_message, current_date)
        
        return {
            "success": True,
            "data": data,
            "action": "log"
        }
    
    def extract_with_regex(self, message: str, current_date: str) -> Dict[str, Any]:
        """Extract information using regex patterns"""
        message_lower = message.lower()
        
        data = {
            "hcp_name": "",
            "interaction_type": "Meeting",
            "date": current_date,
            "time": datetime.now().strftime("%H:%M"),
            "attendees": [],
            "topics_discussed": [],
            "materials_shared": [],
            "samples_distributed": [],
            "sentiment": "Neutral",
            "outcomes": "",
            "follow_up_actions": []
        }
        
        # Extract HCP name
        name_patterns = [
            r'dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)',
            r'with\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)'
        ]
        
        for pattern in name_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                data["hcp_name"] = f"Dr. {match.group(1)}"
                break
        
        # Extract sentiment
        positive_words = ['positive', 'good', 'excellent', 'great', 'happy']
        negative_words = ['negative', 'bad', 'poor', 'concerned']
        
        if any(word in message_lower for word in positive_words):
            data["sentiment"] = "Positive"
        elif any(word in message_lower for word in negative_words):
            data["sentiment"] = "Negative"
        
        # Extract topics
        topics = []
        if 'product' in message_lower:
            topics.append("Product discussion")
        if 'efficacy' in message_lower:
            topics.append("Product efficacy")
        if 'clinical' in message_lower:
            topics.append("Clinical results")
        
        data["topics_discussed"] = topics if topics else ["General discussion"]
        
        # Extract materials
        if 'brochure' in message_lower:
            data["materials_shared"].append("Brochures")
        if 'sample' in message_lower:
            data["samples_distributed"].append("Product samples")
        
        # Generate outcomes
        if data["sentiment"] == "Positive":
            data["outcomes"] = "Positive feedback received"
            data["follow_up_actions"] = ["Schedule follow-up in 2 weeks", "Send additional information"]
        elif data["sentiment"] == "Negative":
            data["outcomes"] = "Concerns raised"
            data["follow_up_actions"] = ["Address concerns", "Schedule follow-up call"]
        else:
            data["outcomes"] = "Product discussed"
            data["follow_up_actions"] = ["Follow up with more information"]
        
        return data
    
    def edit_interaction(self, user_message: str, current_data: Dict[str, Any]) -> Dict[str, Any]:
        """Edit specific fields"""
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
            "action": "edit"
        }
    
    def clear_interaction(self) -> Dict[str, Any]:
        """Clear all fields"""
        return {
            "success": True,
            "data": {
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
            },
            "action": "clear",
            "message": "All fields cleared"
        }
    
    def suggest_followup(self, current_data: Dict[str, Any]) -> Dict[str, Any]:
        """Suggest follow-up actions"""
        suggestions = ["Schedule follow-up meeting", "Send additional information"]
        
        updated_data = current_data.copy()
        current_followups = current_data.get("follow_up_actions", [])
        updated_data["follow_up_actions"] = list(set(current_followups + suggestions))
        
        return {
            "success": True,
            "data": updated_data,
            "action": "suggest_followup",
            "message": f"Suggested: {', '.join(suggestions)}"
        }
    
    def validate_interaction(self, current_data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate interaction data"""
        missing_fields = []
        
        if not current_data.get("hcp_name"):
            missing_fields.append("HCP Name")
        if not current_data.get("date"):
            missing_fields.append("Date")
        
        is_valid = len(missing_fields) == 0
        message = "✓ Valid and complete!" if is_valid else f"Missing: {', '.join(missing_fields)}"
        
        return {
            "success": True,
            "action": "validate",
            "message": message,
            "validation": {"is_valid": is_valid, "missing_fields": missing_fields}
        }