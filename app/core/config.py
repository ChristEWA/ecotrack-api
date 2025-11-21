from pydantic_settings import BaseSettings
from typing import List, Optional
from pydantic import validator

class Settings(BaseSettings):
    # Project
    PROJECT_NAME: str = "EcoTrack API"
    PROJECT_VERSION: str = "1.0.0"  # ✅ Version cohérente
    API_V1_STR: str = "/api/v1"
    
    # Database
    DATABASE_URL: str = "sqlite:///./ecotrack.db"  # ✅ SQLite pour le développement
    # DATABASE_URL: str = "postgresql://ecotrack_user:password123@localhost:5432/ecotrack"  # Pour production
    
    # Security
    SECRET_KEY: str = "your-super-secure-secret-key-change-in-production-2024"  # ✅ Plus sécurisé
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000", 
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ]  # ✅ Ajout des origines FastAPI
    
    # External APIs
    OPENAQ_API_URL: str = "https://api.openaq.org/v2/"
    ADEME_API_URL: str = "https://data.ademe.fr/api/v1/"  # ✅ Version API corrigée
    OPEN_METEO_URL: str = "https://api.open-meteo.com/v1/"  # ✅ Ajout source météo
    
    # Upload & Files
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB  # ✅ Pour fichiers CSV
    ALLOWED_EXTENSIONS: List[str] = ["csv", "json", "txt"]
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60  # ✅ Protection API
    
    # Environment
    ENVIRONMENT: str = "development"  # ✅ development/staging/production
    
    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v):
        """Valider et formater les origines CORS"""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v
    
    @validator("DATABASE_URL")
    def validate_database_url(cls, v):
        """Valider l'URL de base de données"""
        if not v:
            raise ValueError("DATABASE_URL must be set")
        return v
    
    @validator("SECRET_KEY")
    def validate_secret_key(cls, v):
        """Valider la clé secrète"""
        if v == "your-super-secure-secret-key-change-in-production-2024":
            print("⚠️  ATTENTION: Utilisation de la clé secrète par défaut - Changez en production!")
        if len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        return v

    class Config:
        env_file = ".env"
        case_sensitive = True
        env_file_encoding = "utf-8"  # ✅ Encodage explicite

settings = Settings()