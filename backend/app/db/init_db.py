from app.db.database import engine
from app.models.interaction import Base

def init_database():
    """Create database tables"""
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_database()