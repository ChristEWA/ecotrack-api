from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.services.auth import hash_password
from typing import List, Optional, Dict

def create_user(user_data: UserCreate) -> User:
    """
    Crée un nouvel utilisateur
    """
    db = next(get_db())
    try:
        # Vérifier si l'email existe déjà
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise ValueError("Un utilisateur avec cet email existe déjà")
        
        # Hasher le mot de passe
        hashed_password = hash_password(user_data.password)
        
        # Créer l'utilisateur
        user = User(
            email=user_data.email,
            hashed_password=hashed_password,
            full_name=user_data.full_name,
            role=user_data.role,
            is_active=True
        )
        
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except Exception as e:
        db.rollback()
        raise e

def get_user_by_id(user_id: int) -> Optional[User]:
    """
    Récupère un utilisateur par son ID
    """
    db = next(get_db())
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(email: str) -> Optional[User]:
    """
    Récupère un utilisateur par son email
    """
    db = next(get_db())
    return db.query(User).filter(User.email == email).first()

def list_users(skip: int = 0, limit: int = 100, filters: Optional[Dict] = None) -> List[User]:
    """
    Liste tous les utilisateurs avec pagination et filtres
    """
    db = next(get_db())
    query = db.query(User)
    
    # Appliquer les filtres
    if filters:
        if "is_active" in filters:
            query = query.filter(User.is_active == filters["is_active"])
        if "role" in filters:
            query = query.filter(User.role == filters["role"])
    
    return query.offset(skip).limit(limit).all()

def update_user(user_id: int, user_data: UserUpdate) -> Optional[User]:
    """
    Met à jour un utilisateur
    """
    db = next(get_db())
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        
        # Mettre à jour les champs fournis
        update_data = user_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        db.commit()
        db.refresh(user)
        return user
    except Exception as e:
        db.rollback()
        raise e

def delete_user(user_id: int) -> bool:
    """
    Supprime (désactive) un utilisateur
    """
    db = next(get_db())
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False
        
        # Désactiver l'utilisateur au lieu de le supprimer
        user.is_active = False
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e

def get_users_count() -> int:
    """
    Retourne le nombre total d'utilisateurs
    """
    db = next(get_db())
    return db.query(User).count()
def deactivate_user(db: Session, user_id: int):
    """
    Désactive un utilisateur en mettant is_active à False
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None
    
    user.is_active = False
    db.commit()
    db.refresh(user)
    return user