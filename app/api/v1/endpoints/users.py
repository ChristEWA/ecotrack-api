from fastapi import APIRouter, HTTPException, status, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.schemas.user import UserCreate, UserOut, UserUpdate
from app.models.user import User
from app.services.user_service import (
    create_user,
    get_user_by_id,
    list_users,
    update_user,
    deactivate_user
)
from app.core.database import get_db
from app.core.security import require_admin, require_active_user

router = APIRouter()

# ---- Inscription publique (dans auth.py normalement !)
@router.post(
    "/register",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED,
    summary="Inscription utilisateur publique",
    description="Permet à un visiteur de s'inscrire (rôle USER par défaut)"
)
async def public_register(user_data: UserCreate, db: Session = Depends(get_db)):
    try:
        user = create_user(db, user_data, role="user")
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

# ---- Suivi CRUD admin uniquement
@router.get(
    "/{user_id}",
    response_model=UserOut,
    summary="Obtenir les infos d'un utilisateur",
    tags=["Users 👥"]
)
async def read_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    user = get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return user

@router.get(
    "/",
    response_model=List[UserOut],
    summary="Lister tous les utilisateurs",
    tags=["Users 👥"]
)
async def list_all_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    return list_users(db, skip=skip, limit=limit)

@router.put(
    "/{user_id}",
    response_model=UserOut,
    summary="Modifier utilisateur (rôle/statut)",
    tags=["Users 👥"]
)
async def update_user_route(
    user_id: int,
    changes: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    try:
        return update_user(db, user_id, changes)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete(
    "/{user_id}",
    summary="Désactiver un utilisateur",
    tags=["Users 👥"]
)
async def deactivate_user_route(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    try:
        deactivate_user(db, user_id)
        return {"detail": "Utilisateur désactivé"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
