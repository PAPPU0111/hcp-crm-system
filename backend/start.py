#!/usr/bin/env python
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

if not os.getenv("GROQ_API_KEY"):
    print("❌ ERROR: GROQ_API_KEY not found in .env file")
    sys.exit(1)

if __name__ == "__main__":
    import uvicorn
    print("\n🚀 Starting HCP CRM Backend Server...")
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)