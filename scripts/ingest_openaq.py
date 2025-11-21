import sys
import os
import requests
from datetime import datetime

# ✅ CORRECTION DU CHEMIN RACINE
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
sys.path.insert(0, project_root)

try:
    from app.core.database import SessionLocal
    from app.models.indicator import Indicator
    from app.models.zone import Zone
    print("✅ Import des modules réussi")
except ImportError as e:
    print(f"❌ Erreur import: {e}")
    print(f"C:\Users\chris\ecotrack-api\scripts")
    sys.exit(1)

def fetch_openaq_data(city: str = "Paris", limit: int = 50):
    """Récupère les données de qualité de l'air depuis OpenAQ"""
    print(f"🌫️  Recherche de données OpenAQ pour {city}...")
    
    url = "https://api.openaq.org/v2/measurements"
    params = {
        "city": city,
        "limit": limit,
        "order_by": "datetime"
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        print(f"✅ {len(data.get('results', []))} mesures OpenAQ trouvées")
        return data
    except Exception as e:
        print(f"❌ Erreur OpenAQ: {e}")
        return None

def save_openaq_indicators(data: dict):
    """Sauvegarde les données OpenAQ en base"""
    if not data or 'results' not in data:
        print("❌ Aucune donnée OpenAQ à sauvegarder")
        return
    
    db = SessionLocal()
    count = 0
    
    try:
        for measurement in data.get('results', []):
            # Vérifier les données minimales
            if 'value' not in measurement or 'parameter' not in measurement:
                continue
            
            city = measurement.get('city', 'Inconnu')
            
            # Créer ou récupérer la zone
            zone = db.query(Zone).filter(Zone.name == city).first()
            if not zone:
                zone = Zone(name=city, postal_code=None)
                db.add(zone)
                db.commit()
                db.refresh(zone)
                print(f"📍 Nouvelle zone créée: {city}")
            
            # Créer l'indicateur
            indicator = Indicator(
                type=f"air_quality_{measurement['parameter']}",
                value=measurement['value'],
                unit=measurement.get('unit', 'unknown'),
                zone_id=zone.id,
                timestamp=datetime.now(),
                source="openaq",
                metadata={
                    'city': measurement.get('city'),
                    'country': measurement.get('country'),
                    'location': measurement.get('location'),
                    'parameter': measurement.get('parameter')
                }
            )
            
            db.add(indicator)
            count += 1
        
        db.commit()
        print(f"✅ {count} indicateurs OpenAQ sauvegardés avec succès")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erreur sauvegarde: {e}")
    finally:
        db.close()

def main():
    print("=" * 50)
    print("🚀 DÉMARRAGE INGESTION OPENAQ")
    print("=" * 50)
    
    data = fetch_openaq_data("Paris", 30)
    if data:
        save_openaq_indicators(data)
    else:
        print("❌ Échec de la récupération des données OpenAQ")

if __name__ == "__main__":
    main()