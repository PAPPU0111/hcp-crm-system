from langchain_groq import ChatGroq
import os
import json
import re
from pathlib import Path

def get_llm():
    """Initialize Groq LLM with currently supported models"""
    
    # Get API key
    api_key = os.environ.get("GROQ_API_KEY")
    
    if not api_key:
        # Try reading from .env
        env_path = Path(__file__).parent.parent / ".env"
        if env_path.exists():
            with open(env_path, 'r') as f:
                for line in f:
                    if line.startswith('GROQ_API_KEY'):
                        api_key = line.split('=')[1].strip()
                        break
    
    if not api_key:
        raise Exception("GROQ_API_KEY not found")
    
    print(f"✅ API Key loaded: {api_key[:20]}...")
    
    # CURRENT WORKING MODELS
    working_models = [
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
        "qwen/qwen3-32b",
    ]
    
    for model in working_models:
        try:
            print(f"🔄 Trying model: {model}")
            llm = ChatGroq(
                api_key=api_key,
                model=model,
                temperature=0.1,
                max_tokens=1000,
                timeout=30
            )
            # Test the connection
            test_response = llm.invoke("Say 'connected'")
            print(f"✅ Successfully connected with: {model}")
            return llm
        except Exception as e:
            print(f"⚠️  {model} failed: {str(e)[:100]}")
            continue
    
    raise Exception("No working Groq models found")