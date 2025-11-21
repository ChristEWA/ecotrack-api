import requests
from app.services.indicator_service import create_indicator
from app.services.indicator_service import create_zone

def ingest_openaq_sample():
    # minimal example — production: use pagination, robust handling
    url = "https://api.openaq.org/v2/latest?limit=5"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    created = []
    for item in data.get("results", []):
        zone_name = item.get("city") or item.get("location")
        zone = create_zone({"name": zone_name, "description": "Imported from OpenAQ"}) if zone_name else None
        for meas in item.get("measurements", []):
            payload = {
                "name": meas.get("parameter"),
                "unit": meas.get("unit"),
                "value": meas.get("value"),
                "zone_id": zone.id if zone else None
            }
            created.append(create_indicator(payload))
    return created
