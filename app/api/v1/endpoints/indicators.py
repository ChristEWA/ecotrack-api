from fastapi import APIRouter, HTTPException, Query, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from sqlalchemy import String

from app.schemas.indicator import IndicatorCreate, IndicatorOut, IndicatorUpdate
from app.models.user import User
from app.models.indicator import Indicator
from app.services.indicator_service import (
    create_indicator, 
    list_indicators, 
    get_indicator_by_id, 
    update_indicator, 
    delete_indicator
)
from app.core.database import get_db
from app.core.security import get_current_user, require_admin

router = APIRouter()

# CRÉATION (Admin uniquement - selon l'énoncé)
@router.post(
    "/",
    response_model=IndicatorOut,
    status_code=status.HTTP_201_CREATED,
    summary="Ajouter un indicateur environnemental",
    description="Créer un nouvel indicateur environnemental. Réservé aux administrateurs.",
    tags=["Indicators 📊"]
)
async def add_indicator(
    payload: IndicatorCreate, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(require_admin)  # ✅ Admin seulement
):
    """
    Créer un nouvel indicateur environnemental.
    
    - **type**: Type d'indicateur (air_quality, co2, energy, waste)
    - **value**: Valeur numérique de l'indicateur
    - **unit**: Unité de mesure
    - **timestamp**: Date et heure de la mesure
    - **metadata**: Métadonnées supplémentaires (JSON)
    - **zone_id**: ID de la zone géographique
    - **source_id**: ID de la source de données
    
    Requiert les droits administrateur.
    """
    try:
        return create_indicator(db, payload, current_user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erreur interne du serveur")

# LISTER avec filtres avancés (Tous utilisateurs authentifiés)
@router.get(
    "/",
    response_model=List[IndicatorOut],
    summary="Lister les indicateurs environnementaux",
    description="Récupérer la liste des indicateurs avec pagination, filtres avancés et recherche textuelle.",
    tags=["Indicators 📊"]
)
async def get_indicators(
    skip: int = Query(0, ge=0, description="Nombre d'enregistrements à sauter (pagination)"),
    limit: int = Query(100, ge=1, le=1000, description="Nombre maximum d'enregistrements à retourner"),
    zone_id: Optional[int] = Query(None, description="Filtrer par ID de zone géographique"),
    indicator_type: Optional[str] = Query(None, description="Type d'indicateur: air_quality, co2, energy, waste"),
    start_date: Optional[datetime] = Query(None, description="Date de début pour le filtrage (incluse)"),
    end_date: Optional[datetime] = Query(None, description="Date de fin pour le filtrage (incluse)"),
    source_id: Optional[int] = Query(None, description="Filtrer par ID de source de données"),
    search: Optional[str] = Query(None, description="Recherche textuelle dans les métadonnées"),  # ✅ Recherche textuelle
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # ✅ Tous users authentifiés
):
    """
    Récupérer les indicateurs environnementaux avec filtres avancés.
    
    - **Pagination**: skip et limit pour la pagination
    - **Filtres**: par zone, type, dates, source
    - **Recherche**: texte dans les métadonnées
    - **Tri**: par date de mesure (plus récent en premier)
    
    Accessible à tous les utilisateurs authentifiés.
    """
    try:
        # Construction des filtres
        filters = {}
        if zone_id:
            filters["zone_id"] = zone_id
        if indicator_type:
            filters["indicator_type"] = indicator_type
        if start_date:
            filters["start_date"] = start_date
        if end_date:
            filters["end_date"] = end_date
        if source_id:
            filters["source_id"] = source_id
        if search:
            filters["search"] = search
            
        return list_indicators(db, skip=skip, limit=limit, filters=filters)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erreur interne du serveur")

# DÉTAIL d'un indicateur (Tous utilisateurs authentifiés)
@router.get(
    "/{indicator_id}",
    response_model=IndicatorOut,
    summary="Obtenir les détails d'un indicateur",
    description="Récupérer les informations détaillées d'un indicateur spécifique par son ID.",
    tags=["Indicators 📊"]
)
async def get_indicator(
    indicator_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # ✅ Tous users authentifiés
):
    """
    Obtenir les détails complets d'un indicateur environnemental.
    
    - **indicator_id**: ID unique de l'indicateur
    
    Retourne toutes les informations de l'indicateur, y compris les métadonnées.
    """
    indicator = get_indicator_by_id(db, indicator_id)
    if not indicator:
        raise HTTPException(
            status_code=404, 
            detail=f"Indicateur avec ID {indicator_id} non trouvé"
        )
    return indicator

# MODIFICATION (Admin uniquement)
@router.put(
    "/{indicator_id}",
    response_model=IndicatorOut,
    summary="Modifier un indicateur",
    description="Mettre à jour les informations d'un indicateur. Réservé aux administrateurs.",
    tags=["Indicators 📊"]
)
async def update_indicator_route(
    indicator_id: int,
    indicator_update: IndicatorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)  # ✅ Admin seulement
):
    """
    Modifier un indicateur environnemental existant.
    
    - **indicator_id**: ID de l'indicateur à modifier
    - **value**: Nouvelle valeur (optionnelle)
    - **unit**: Nouvelle unité (optionnelle)  
    - **metadata**: Nouvelles métadonnées (optionnelles)
    
    Seuls les champs fournis seront mis à jour.
    Requiert les droits administrateur.
    """
    try:
        updated_indicator = update_indicator(db, indicator_id, indicator_update)
        if not updated_indicator:
            raise HTTPException(
                status_code=404, 
                detail=f"Indicateur avec ID {indicator_id} non trouvé"
            )
        return updated_indicator
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erreur lors de la modification")

# SUPPRESSION (Admin uniquement)
@router.delete(
    "/{indicator_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Supprimer un indicateur",
    description="Supprimer définitivement un indicateur. Réservé aux administrateurs.",
    tags=["Indicators 📊"]
)
async def delete_indicator_route(
    indicator_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)  # ✅ Admin seulement
):
    """
    Supprimer un indicateur environnemental.
    
    - **indicator_id**: ID de l'indicateur à supprimer
    
    La suppression est définitive.
    Requiert les droits administrateur.
    """
    try:
        deleted = delete_indicator(db, indicator_id)
        if not deleted:
            raise HTTPException(
                status_code=404, 
                detail=f"Indicateur avec ID {indicator_id} non trouvé"
            )
        return  # 204 No Content
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Erreur lors de la suppression: {str(e)}"
        )