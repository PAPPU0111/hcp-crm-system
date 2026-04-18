"""Mock LLM fallback when Groq API is unavailable"""
import json
import re
from datetime import datetime

class MockLLM:
    def invoke(self, prompt):
        class Response:
            def __init__(self, content):
                self.content = content
        
        prompt_text = str(prompt).lower()
        
        response_data = {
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
        
        # Extract HCP name
        name_match = re.search(r'dr\.?\s+([a-z]+(?:\s+[a-z]+)?)', prompt_text, re.IGNORECASE)
        if name_match:
            response_data["hcp_name"] = f"Dr. {name_match.group(1).title()}"
        
        # Extract sentiment
        if any(w in prompt_text for w in ['positive', 'good', 'excellent']):
            response_data["sentiment"] = "Positive"
        elif any(w in prompt_text for w in ['negative', 'bad', 'poor']):
            response_data["sentiment"] = "Negative"
        
        # Extract topics
        topics = []
        if 'product' in prompt_text:
            topics.append("Product discussion")
        if 'efficacy' in prompt_text:
            topics.append("Product efficacy")
        if 'clinical' in prompt_text:
            topics.append("Clinical results")
        response_data["topics_discussed"] = topics if topics else ["General discussion"]
        
        # Extract materials
        if 'brochure' in prompt_text:
            response_data["materials_shared"].append("Brochures")
        if 'sample' in prompt_text:
            response_data["samples_distributed"].append("Product samples")
        
        # Generate outcomes
        if response_data["sentiment"] == "Positive":
            response_data["outcomes"] = "Positive feedback received"
            response_data["follow_up_actions"] = ["Schedule follow-up in 2 weeks", "Send additional information"]
        elif response_data["sentiment"] == "Negative":
            response_data["outcomes"] = "Concerns raised"
            response_data["follow_up_actions"] = ["Address concerns", "Schedule follow-up call"]
        else:
            response_data["outcomes"] = "Product discussed"
            response_data["follow_up_actions"] = ["Follow up with more information"]
        
        return Response(json.dumps(response_data))

def get_mock_llm():
    print("🤖 Using Mock LLM Mode")
    return MockLLM()