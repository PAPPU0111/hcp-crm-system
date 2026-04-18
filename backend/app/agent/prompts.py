# LOG_EXTRACTION_PROMPT - Fixed
LOG_EXTRACTION_PROMPT = """
You are an AI assistant for HCP interaction logging. Extract information from this message and return ONLY valid JSON.

User message: {message}
Current date: {current_date}

Return a JSON object with these exact fields:
{{
    "hcp_name": "full name with title",
    "interaction_type": "Meeting/Call/Email/Conference",
    "date": "YYYY-MM-DD format",
    "time": "HH:MM format", 
    "attendees": ["name1", "name2"],
    "topics_discussed": ["topic1", "topic2"],
    "materials_shared": ["material1", "material2"],
    "samples_distributed": ["sample1", "sample2"],
    "sentiment": "Positive/Neutral/Negative",
    "outcomes": "summary of outcomes",
    "follow_up_actions": ["action1", "action2"]
}}

If information not mentioned, use empty string for text fields, empty list for array fields.
Return ONLY the JSON, no other text or explanation.
"""

# EDIT_EXTRACTION_PROMPT - Fixed
EDIT_EXTRACTION_PROMPT = """
Current interaction data: {current_data}
User wants to change: {message}

Return ONLY a JSON object with fields to update.
Example: {{"sentiment": "Positive", "hcp_name": "Dr. Smith"}}

Available fields: hcp_name, interaction_type, date, time, attendees, topics_discussed, materials_shared, samples_distributed, sentiment, outcomes, follow_up_actions

Return ONLY the JSON, no other text.
"""

# FOLLOWUP_SUGGESTION_PROMPT - Fixed
FOLLOWUP_SUGGESTION_PROMPT = """
Based on this interaction: {interaction_data}

Suggest 2-3 specific follow-up actions.

Return ONLY a JSON array of strings.
Example: ["Schedule follow-up meeting", "Send additional information", "Provide clinical data"]
"""

# VALIDATION_PROMPT - Fixed
VALIDATION_PROMPT = """
Validate this interaction data: {interaction_data}

Return ONLY a JSON object with these fields:
{{
    "is_valid": true or false,
    "missing_fields": ["field1", "field2"],
    "warnings": ["warning1", "warning2"],
    "suggestions": ["suggestion1", "suggestion2"]
}}
"""