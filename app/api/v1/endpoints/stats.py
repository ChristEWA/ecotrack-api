from fastapi import APIRouter, Query, HTTPException
from typing import Dict, Optional, List
from datetime import datetime

router = APIRouter()


# --- Résumé global ---
@router.get("/summary", summary="Résumé global des statistiques")
def stats_summary() -> Dict[str, int]:
    return {
        "users": 10,
        "indicators": 5,
        "zones": 3
    }


# --- Moyennes pollution de l'air ---
@router.get(
    "/air/averages",
    summary="Moyennes des polluants sur une période"
)
async def get_air_averages(
    from_date: datetime = Query(..., description="Date de début (yyyy-mm-dd)"),
    to_date: datetime = Query(..., description="Date de fin (yyyy-mm-dd)"),
    zone: Optional[int] = Query(None, description="ID de la zone (optionnel)")
) -> Dict[str, float]:

    if from_date > to_date:
        raise HTTPException(status_code=400, detail="from_date doit être avant to_date")

    # Placeholder jusqu’à ce que tu connectes la DB
    return {
        "pm25_avg": 12.5,
        "pm10_avg": 20.1,
        "no2_avg": 33.4,
        "o3_avg": 15.2,
        "zone": zone,
        "from": from_date,
        "to": to_date
    }


# --- Tendances CO2 ---
@router.get(
    "/co2/trend",
    summary="Tendance CO2 sur une période"
)
async def get_co2_trend(
    zone: Optional[int] = Query(None, description="ID de la zone (optionnel)"),
    period: str = Query("monthly", description="Période: daily, weekly, monthly")
) -> Dict[str, List]:

    if period not in ["daily", "weekly", "monthly"]:
        raise HTTPException(status_code=400, detail="period doit être daily, weekly ou monthly")

    # Placeholder
    return {
        "period": period,
        "zone": zone,
        "values": [410.2, 412.5, 415.8, 413.1, 417.3]
    }
