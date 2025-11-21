from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ZoneBase(BaseModel):
    name: str
    description: Optional[str] = None
    latitude: float
    longitude: float
    radius: float  # en mètres

class ZoneCreate(ZoneBase):
    pass

class Zone(ZoneBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Remplace orm_mode = True pour Pydantic v2

class ZoneUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radius: Optional[float] = None

# CORRECTION : Cette classe doit être au même niveau que les autres classes
class ZoneOut(ZoneBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True