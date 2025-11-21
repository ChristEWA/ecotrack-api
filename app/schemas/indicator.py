from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class IndicatorBase(BaseModel):
    type: str
    value: float  
    unit: str
    timestamp: datetime
    indicator_metadata: Optional[Dict[str, Any]] = None

class IndicatorCreate(IndicatorBase):
    zone_id: int
    source_id: int

class IndicatorUpdate(BaseModel):
    value: Optional[float] = None
    unit: Optional[str] = None  
    indicator_metadata: Optional[Dict[str, Any]] = None

# ✅ AJOUTER cette classe manquante
class Indicator(IndicatorBase):
    id: int
    zone_id: int
    source_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class IndicatorOut(IndicatorBase):
    id: int
    zone_id: int
    source_id: int
    created_at: datetime

    class Config:
        from_attributes = True