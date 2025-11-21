from sqlalchemy import Column, String, Text, Integer, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    url = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # ✅ CORRIGÉ
    indicators = relationship("Indicator", back_populates="source", lazy="select")