from fastapi import APIRouter, HTTPException, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.schemas.zone import ZoneCreate, ZoneOut, ZoneUpdate
from app.models.user import User
from app.services.zone_service import (
    create_zone,
    list_zones,
    get_zone_by_id,
    update_zone,
    delete_zone
)
from app.core.database import get_db
from app.core.security import get_current_user, require_admin

router = APIRouter()

# CRÉATION d'une zone (admin uniquement)
@router.post(
    "/",
    response_model=ZoneOut,
    status_code=status.HTTP_201_CREATED,
    summary="Ajouter une zone",
    tags=["Zones 📍"]
)
async def add_zone(
    payload: ZoneCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    try:
        return create_zone(db, payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# LISTER les zones (tout utilisateur authentifié)
@router.get(
    "/",
    response_model=List[ZoneOut],
    summary="Liste des zones",
    tags=["Zones 📍"]
)
async def get_zones(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return list_zones(db, skip, limit)

# DÉTAILS d'une zone (tout utilisateur authentifié)
@router.get(
    "/{zone_id}",
    response_model=ZoneOut,
    summary="Détails d'une zone",
    tags=["Zones 📍"]
)
async def get_zone(
    zone_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    zone = get_zone_by_id(db, zone_id)
    if not zone:
        raise HTTPException(status_code=404, detail="Zone non trouvée")
    return zone

# MODIFIER une zone (admin uniquement)
@router.put(
    "/{zone_id}",
    response_model=ZoneOut,
    summary="Modifier une zone",
    tags=["Zones 📍"]
)
async def update_zone_route(
    zone_id: int,
    changes: ZoneUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    updated = update_zone(db, zone_id, changes)
    if not updated:
        raise HTTPException(status_code=404, detail="Zone non trouvée")
    return updated

# SUPPRIMER une zone (admin uniquement)
@router.delete(
    "/{zone_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Supprimer une zone",
    tags=["Zones 📍"]
)
async def delete_zone_route(
    zone_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    deleted = delete_zone(db, zone_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Zone non trouvée")
    return
