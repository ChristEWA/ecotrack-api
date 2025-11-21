import sys
import os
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
    sys.exit(1)

def create_ademe_test_data():
    """Crée des données de test simulées ADEME"""
    print("⚡ Création de données ADEME simulées...")
    
    test_data = {
        "results": [
            {
                "region": "Île-de-France",
                "consommation": 12500,
                "type_energie": "électricité",
                "unite": "MWh",
                "annee": 2024
            },
            {
                "region": "Auvergne-Rhône-Alpes",
                "consommation": 9800,
                "type_energie": "électricité", 
                "unite": "MWh",
                "annee": 2024
            },
            {
                "region": "Provence-Alpes-Côte d'Azur",
                "consommation": 7600,
                "type_energie": "électricité",
                "unite": "MWh",
                "annee": 2024
            },
            {
                "region": "Nouvelle-Aquitaine",
                "consommation": 8200,
                "type_energie": "électricité",
                "unite": "MWh", 
                "annee": 2024
            }
        ]
    }
    
    print(f"✅ {len(test_data['results'])} régions simulées créées")
    return test_data

def save_ademe_indicators(data: dict):
    """Sauvegarde les données ADEME en base"""
    db = SessionLocal()
    count = 0
    
    try:
        for item in data.get('results', []):
            region = item.get('region', 'Inconnu')
            
            # Créer ou récupérer la zone
            zone = db.query(Zone).filter(Zone.name == region).first()
            if not zone:
                zone = Zone(name=region, postal_code=None)
                db.add(zone)
                db.commit()
                db.refresh(zone)
                print(f"📍 Nouvelle zone créée: {region}")
            
            # Créer l'indicateur
            indicator = Indicator(
                type="energy_consumption",
                value=float(item.get('consommation', 0)),
                unit=item.get('unite', 'MWh'),
                zone_id=zone.id,
                timestamp=datetime.now(),
                source="ademe",
                metadata={
                    'region': item.get('region'),
                    'type_energie': item.get('type_energie'),
                    'annee': item.get('annee')
                }
            )
            
            db.add(indicator)
            count += 1
        
        db.commit()
        print(f"✅ {count} indicateurs ADEME sauvegardés avec succès")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erreur sauvegarde ADEME: {e}")
    finally:
        db.close()

def main():
    print("=" * 50)
    print("🚀 DÉMARRAGE INGESTION ADEME")
    print("=" * 50)
    
    data = create_ademe_test_data()
    save_ademe_indicators(data)

if __name__ == "__main__":
    main()