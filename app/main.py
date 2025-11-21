from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from app.core.config import settings

def create_app() -> FastAPI:
    app = FastAPI(
        title="🌍 EcoTrack API",
        version=settings.PROJECT_VERSION,
        description="API complète de suivi d'indicateurs environnementaux pour la surveillance de la qualité de l'air, des émissions CO2, de la consommation énergétique et de la gestion des déchets.",
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        docs_url="/docs",
        redoc_url="/redoc",
        contact={
            "name": "Support Technique EcoTrack",
            "email": "support@ecotrack.fr",
            "url": "https://github.com/ecotrack-api",
        },
        license_info={
            "name": "MIT",
            "url": "https://opensource.org/licenses/MIT",
        },
        servers=[
            {
                "url": "http://localhost:8000",
                "description": "🚀 Serveur de Développement"
            },
            {
                "url": "https://api.ecotrack.fr",
                "description": "📈 Production"
            }
        ],
    )
    
    # Configuration CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.BACKEND_CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Inclure les routes API
    from app.api.v1.api import api_router
    app.include_router(api_router, prefix=settings.API_V1_STR)
    
    # ✅ AJOUTER LES ROUTES ICI, APRÈS LA CRÉATION DE L'APP
    @app.get("/", include_in_schema=False)
    async def root():
        return {
            "message": "🌱 Bienvenue sur EcoTrack API",
            "version": "1.0.0",
            "docs": "/docs",
            "description": "API de suivi d'indicateurs environnementaux"
        }
    
    @app.get("/health", include_in_schema=False)
    async def health_check():
        return {"status": "healthy", "service": "EcoTrack API"}
    
    @app.get("/info", include_in_schema=False)
    async def api_info():
        return {
            "name": "EcoTrack API",
            "version": settings.PROJECT_VERSION,
            "description": "Service API complet pour le suivi d'indicateurs environnementaux",
            "endpoints": {
                "authentication": f"{settings.API_V1_STR}/auth",
                "users": f"{settings.API_V1_STR}/users",
                "indicators": f"{settings.API_V1_STR}/indicators",
                "zones": f"{settings.API_V1_STR}/zones",
                "statistics": f"{settings.API_V1_STR}/stats"
            }
        }
    
    # Personnalisation OpenAPI
    def custom_openapi():
        if app.openapi_schema:
            return app.openapi_schema
        
        openapi_schema = get_openapi(
            title=app.title,
            version=app.version,
            description=app.description,
            routes=app.routes,
        )
        
        # Ajouter des métadonnées supplémentaires
        openapi_schema["info"]["x-logo"] = {
            "url": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png",
            "backgroundColor": "#FFFFFF"
        }
        
        app.openapi_schema = openapi_schema
        return app.openapi_schema
    
    app.openapi = custom_openapi
    
    return app

app = create_app()