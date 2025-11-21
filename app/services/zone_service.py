from sqlalchemy.orm import Session
from app.models.zone import Zone
from app.schemas.zone import ZoneCreate, ZoneUpdate


def create_zone(db: Session, payload: ZoneCreate):
    zone = Zone(
        name=payload.name,
        latitude=payload.latitude,
        longitude=payload.longitude,
        radius=payload.radius
    )
    db.add(zone)
    db.commit()
    db.refresh(zone)
    return zone


def list_zones(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Zone).offset(skip).limit(limit).all()


def get_zone_by_id(db: Session, zone_id: int):
    return db.query(Zone).filter(Zone.id == zone_id).first()


def update_zone(db: Session, zone_id: int, payload: ZoneUpdate):
    zone = db.query(Zone).filter(Zone.id == zone_id).first()
    if not zone:
        return None

    for key, value in payload.dict(exclude_unset=True).items():
        setattr(zone, key, value)

    db.commit()
    db.refresh(zone)
    return zone


def delete_zone(db: Session, zone_id: int):
    zone = db.query(Zone).filter(Zone.id == zone_id).first()
    if not zone:
        return None

    db.delete(zone)
    db.commit()
    return True
