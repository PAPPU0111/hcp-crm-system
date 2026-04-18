from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models.interaction import Interaction
from app.schemas.interaction import InteractionCreate
from typing import Dict, Any, Optional

class InteractionService:
    def __init__(self):
        self.db = SessionLocal()
    
    def create_or_update(self, interaction_data: Dict[str, Any]) -> Interaction:
        """Create new interaction or update latest"""
        # For simplicity, create new record
        db_interaction = Interaction(**interaction_data)
        self.db.add(db_interaction)
        self.db.commit()
        self.db.refresh(db_interaction)
        return db_interaction
    
    def get_by_id(self, interaction_id: int) -> Optional[Interaction]:
        return self.db.query(Interaction).filter(Interaction.id == interaction_id).first()
    
    def get_latest(self) -> Optional[Interaction]:
        return self.db.query(Interaction).order_by(Interaction.created_at.desc()).first()
    
    def get_all(self, skip: int = 0, limit: int = 100):
        return self.db.query(Interaction).offset(skip).limit(limit).all()