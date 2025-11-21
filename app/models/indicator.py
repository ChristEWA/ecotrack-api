from sqlalchemy import Column, String, Float, DateTime, Integer, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum
from datetime import datetime

class IndicatorType(str, enum.Enum):
    AIR_QUALITY = "air_quality"
    CO2_EMISSIONS = "co2"
    ENERGY_CONSUMPTION = "energy"
    WASTE_MANAGEMENT = "waste"

class Indicator(Base):
    __tablename__ = "indicators"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String, nullable=False, index=True)
    value = Column(Float, nullable=False)
    unit = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False, index=True)
    indicator_metadata = Column(JSON, nullable=True)
    
    zone_id = Column(Integer, ForeignKey("zones.id"))
    source_id = Column(Integer, ForeignKey("sources.id"))
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # ✅ CORRIGÉ : Ajouter les paramètres de relation
    zone = relationship("Zone", back_populates="indicators", lazy="select")
    source = relationship("Source", back_populates="indicators", lazy="select")