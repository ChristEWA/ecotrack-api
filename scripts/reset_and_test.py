import sys
import os

# ✅ AJOUTER CES LIGNES pour inclure le chemin de l'application
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models.user import User
from app.models.zone import Zone
from app.models.source import Source
from app.models.indicator import Indicator
from app.core.security import get_password_hash
from datetime import datetime, timedelta
import random

def create_test_data():
    """Créer des données de test pour la base"""
    db = SessionLocal()
    try:
        print("🗺️  CRÉATION DES ZONES...")
        # Créer des zones
        zones = [
            Zone(name="Paris Centre", postal_code="75000", latitude=48.8566, longitude=2.3522),
            Zone(name="Lyon Métropole", postal_code="69000", latitude=45.7640, longitude=4.8357),
            Zone(name="Marseille Centre", postal_code="13000", latitude=43.2965, longitude=5.3698),
        ]
        db.add_all(zones)
        db.commit()
        
        # Récupérer les IDs après commit
        for zone in zones:
            db.refresh(zone)
        
        print("📚 CRÉATION DES SOURCES...")
        # Créer des sources
        sources = [
            Source(name="OpenAQ", description="Open Air Quality Database", url="https://openaq.org"),
            Source(name="ADEME", description="Agence de la transition écologique", url="https://data.ademe.fr"),
            Source(name="Capteur Local", description="Capteur de mesure local", url=""),
        ]
        db.add_all(sources)
        db.commit()
        
        for source in sources:
            db.refresh(source)
        
        print("📊 CRÉATION DES INDICATEURS...")
        # Créer des indicateurs de test
        indicators = []
        indicator_types = ["air_quality", "co2", "energy", "waste"]
        units = {"air_quality": "AQI", "co2": "ppm", "energy": "kWh", "waste": "kg"}
        
        for i in range(50):  # Créer 50 indicateurs de test
            indicator_type = random.choice(indicator_types)
            indicator = Indicator(
                type=indicator_type,
                value=random.uniform(10, 100),
                unit=units[indicator_type],
                timestamp=datetime.utcnow() - timedelta(days=random.randint(0, 30)),
                indicator_metadata={"source": "test", "quality": "good"},
                zone_id=random.choice([z.id for z in zones]),
                source_id=random.choice([s.id for s in sources])
            )
            indicators.append(indicator)
        
        db.add_all(indicators)
        db.commit()
        
        print("👥 CRÉATION DES UTILISATEURS...")
        # Créer utilisateurs de test
        users = [
            User(
                email="admin@ecotrack.fr",
                hashed_password=get_password_hash("admin123"),
                full_name="Administrateur EcoTrack",
                role="admin"
            ),
            User(
                email="user@ecotrack.fr", 
                hashed_password=get_password_hash("user123"),
                full_name="Utilisateur Test",
                role="user"
            ),
        ]
        db.add_all(users)
        db.commit()
        
        print(f"✅ Données de test créées:")
        print(f"   - {len(zones)} zones")
        print(f"   - {len(sources)} sources") 
        print(f"   - {len(indicators)} indicateurs")
        print(f"   - {len(users)} utilisateurs")
        
    except Exception as e:
        print(f"❌ Erreur création données: {e}")
        db.rollback()
        raise
    finally:
        db.close()

def main():
    print("🔄 RÉINITIALISATION COMPLÈTE DU SYSTÈME")
    print("=" * 50)
    
    try:
        # Import des modules
        print("✅ Import des modules réussi")
        
        # Réinitialisation base
        print("\n🗄️  RÉINITIALISATION DE LA BASE...")
        Base.metadata.drop_all(bind=engine)
        print("✅ Anciennes tables supprimées")
        
        Base.metadata.create_all(bind=engine)
        print("✅ Nouvelles tables créées")
        
        # Création données de test
        create_test_data()
        
        print("\n🎉 RÉINITIALISATION TERMINÉE AVEC SUCCÈS!")
        
    except Exception as e:
        print(f"\n💥 ERREUR CRITIQUE: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)