from sqlalchemy.orm import Session
from sqlalchemy import String
from typing import Optional, Dict, Any

from app.models.indicator import Indicator
from app.schemas.indicator import IndicatorCreate, IndicatorUpdate

def list_indicators(db: Session, skip: int = 0, limit: int = 100, filters: Dict[str, Any] = None):
    query = db.query(Indicator)
    
    if filters:
        # Filtre par zone
        if "zone_id" in filters and filters["zone_id"] is not None:
            query = query.filter(Indicator.zone_id == filters["zone_id"])
        
        # Filtre par type d'indicateur
        if "indicator_type" in filters and filters["indicator_type"] is not None:
            query = query.filter(Indicator.type == filters["indicator_type"])
        
        # Filtre par dates
        if "start_date" in filters and filters["start_date"] is not None:
            query = query.filter(Indicator.timestamp >= filters["start_date"])
        if "end_date" in filters and filters["end_date"] is not None:
            query = query.filter(Indicator.timestamp <= filters["end_date"])
        
        # Filtre par source
        if "source_id" in filters and filters["source_id"] is not None:
            query = query.filter(Indicator.source_id == filters["source_id"])
        
        # Recherche textuelle dans les métadonnées
        if "search" in filters and filters["search"] is not None:
            search_term = f"%{filters['search']}%"
            # ✅ CHANGÉ : metadata → indicator_metadata
            query = query.filter(Indicator.indicator_metadata.cast(String).ilike(search_term))
    
    # Tri par date de mesure (plus récent en premier)
    query = query.order_by(Indicator.timestamp.desc())
    
    return query.offset(skip).limit(limit).all()

def create_indicator(db: Session, indicator_data: IndicatorCreate, user_id: int) -> Indicator:
    db_indicator = Indicator(**indicator_data.dict())
    db.add(db_indicator)
    db.commit()
    db.refresh(db_indicator)
    return db_indicator

def get_indicator_by_id(db: Session, indicator_id: int) -> Optional[Indicator]:
    return db.query(Indicator).filter(Indicator.id == indicator_id).first()

def update_indicator(db: Session, indicator_id: int, indicator_update: IndicatorUpdate) -> Optional[Indicator]:
    db_indicator = db.query(Indicator).filter(Indicator.id == indicator_id).first()
    if not db_indicator:
        return None
    
    update_data = indicator_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_indicator, field, value)
    
    db.commit()
    db.refresh(db_indicator)
    return db_indicator

def delete_indicator(db: Session, indicator_id: int) -> bool:
    db_indicator = db.query(Indicator).filter(Indicator.id == indicator_id).first()
    if not db_indicator:
        return False
    
    db.delete(db_indicator)
    db.commit()
    return True