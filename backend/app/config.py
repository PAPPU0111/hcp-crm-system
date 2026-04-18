import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:2351@localhost:5432/hcp_crm")
    
    @classmethod
    def validate(cls):
        if not cls.GROQ_API_KEY:
            print("❌ ERROR: GROQ_API_KEY not found in .env file")
            return False
        return True

print(f"📁 Database: {Config.DATABASE_URL}")
print(f"🔑 Groq API Key: {'✓ Loaded' if Config.GROQ_API_KEY else '✗ Missing'}")