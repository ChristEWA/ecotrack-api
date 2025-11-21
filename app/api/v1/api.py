from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, indicators, zones, stats

api_router = APIRouter()

# Inclure tous les routeurs d'endpoints
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(indicators.router, prefix="/indicators", tags=["indicators"])
api_router.include_router(zones.router, prefix="/zones", tags=["zones"])
api_router.include_router(stats.router, prefix="/stats", tags=["statistics"])
