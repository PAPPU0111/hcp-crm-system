from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import interaction
from app.db.database import engine
from app.models.interaction import Base
import os

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HCP CRM System",
    description="AI-Powered Healthcare Professional Interaction Logger",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(interaction.router, prefix="/api", tags=["interactions"])

@app.get("/")
def root():
    return {
        "message": "HCP CRM System API",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/config-check")
def config_check():
    """Debug endpoint to check configuration"""
    return {
        "groq_api_key_loaded": bool(os.getenv("GROQ_API_KEY")),
        "database_url": os.getenv("DATABASE_URL", "Not set"),
        "environment": "production"
    }