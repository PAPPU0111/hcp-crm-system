# Create check_models.py
import os
from dotenv import load_dotenv
from groq import Groq

# Load .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("❌ GROQ_API_KEY not found in .env file")
    print("Please create .env file with GROQ_API_KEY=your_key_here")
    exit(1)

print(f"✅ API Key found: {api_key[:20]}...")

client = Groq(api_key=api_key)

print("\n📋 Available Models:\n")
try:
    models = client.models.list()
    for model in models.data:
        print(f"  ✅ {model.id}")
except Exception as e:
    print(f"Error: {e}")