from pydantic import BaseModel, EmailStr
from typing import Optional

class Login(BaseModel):
    """
    Schéma pour la connexion utilisateur
    """
    email: EmailStr
    password: str

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "votre_mot_de_passe"
            }
        }

class Token(BaseModel):
    """
    Schéma de réponse pour le token JWT
    """
    access_token: str
    token_type: str

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer"
            }
        }

class TokenData(BaseModel):
    """
    Données contenues dans le token JWT
    """
    email: Optional[str] = None
    user_id: Optional[int] = None