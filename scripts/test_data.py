import sys
import os
from datetime import datetime, timedelta
import random

print("🔍 VÉRIFICATION DE L'ENVIRONNEMENT ET CRÉATION DE DONNÉES TEST")
print("=" * 60)

# ✅ CORRECTION DU CHEMIN RACINE
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
sys.path.insert(0, project_root)

print(f"📁 Racine projet: {project_root}")
print(f"📁 Dossier script: {script_dir}")

# Test des imports
print("\n🧪 TEST DES IMPORTS:")
try:
    from app.core.database import SessionLocal, Base, engine
    from app.models.indicator import Indicator
    from app.models.zone import Zone
    from app.models.user import User
    from app.services.auth import hash_password
    
    print("✅ app.core.database → OK")
    print("✅ app.models.indicator → OK") 
    print("✅ app.models.zone → OK")
    print("✅ app.models.user → OK")
    print("✅ app.services.auth → OK")
    print("\n🎉 TOUS LES IMPORTS FONCTIONNENT !")
    
except ImportError as e:
    print(f"❌ Erreur import: {e}")
    print("\n📂 Contenu de sys.path:")
    for i, path in enumerate(sys.path[:5]):
        print(f"   {i+1}. {path}")
    sys.exit(1)

def create_tables():
    """Crée les tables de la base de données"""
    print("\n🗄️  CRÉATION DES TABLES...")
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Tables créées avec succès")
    except Exception as e:
        print(f"❌ Erreur création tables: {e}")

def create_test_zones(db):
    """Crée des zones de test"""
    print("\n🗺️  CRÉATION DES ZONES...")
    
    zones_data = [
        {"name": "Paris"},
        {"name": "Lyon"},
        {"name": "Marseille"},
        {"name": "Bordeaux"},
        {"name": "Toulouse"},
        {"name": "Nantes"},
        {"name": "Strasbourg"},
        {"name": "Montpellier"},
        {"name": "Lille"},
        {"name": "Rennes"},
    ]
    
    zones = []
    for zone_data in zones_data:
        zone = Zone(**zone_data)
        db.add(zone)
        zones.append(zone)
    
    db.commit()
    
    # Rafraîchir pour avoir les IDs
    for zone in zones:
        db.refresh(zone)
    
    print(f"✅ {len(zones)} zones créées")
    return zones
    
    # Rafraîchir pour avoir les IDs
    for zone in zones:
        db.refresh(zone)
    
    print(f"✅ {len(zones)} zones créées")
    return zones

def create_test_indicators(db, zones):
    """Crée des indicateurs environnementaux de test"""
    print("\n📊 CRÉATION DES INDICATEURS...")
    
    indicator_types = [
        ("air_quality_pm25", "µg/m³", 5, 35),      # PM2.5
        ("air_quality_pm10", "µg/m³", 10, 50),     # PM10  
        ("air_quality_no2", "µg/m³", 10, 80),      # Dioxyde d'azote
        ("air_quality_o3", "µg/m³", 30, 120),      # Ozone
        ("co2_emissions", "tCO2/jour", 50, 300),   # Émissions CO2
        ("energy_consumption", "MWh/jour", 1000, 5000),  # Consommation énergie
        ("waste_collection", "kg/jour", 500, 2000),      # Déchets
        ("water_quality", "index", 60, 95),              # Qualité eau
    ]
    
    indicators_count = 0
    for zone in zones:
        for ind_type, unit, min_val, max_val in indicator_types:
            # Créer 7 jours de données pour chaque indicateur
            for days_ago in range(7):
                indicator = Indicator(
                    type=ind_type,
                    value=round(random.uniform(min_val, max_val), 2),
                    unit=unit,
                    zone_id=zone.id,
                    timestamp=datetime.now() - timedelta(days=days_ago),
                    source="test_data",
                    metadata={
                        "simulated": True,
                        "data_quality": "test",
                        "description": f"Donnée de test {ind_type}"
                    }
                )
                db.add(indicator)
                indicators_count += 1
    
    db.commit()
    print(f"✅ {indicators_count} indicateurs créés")
    return indicators_count

def create_test_users(db):
    """Crée des utilisateurs de test"""
    print("\n👥 CRÉATION DES UTILISATEURS...")
    
    users_data = [
        {
            "email": "admin@ecotrack.fr", 
            "password": "admin123", 
            "role": "admin", 
            "full_name": "Administrateur EcoTrack",
            "is_active": True
        },
        {
            "email": "user@ecotrack.fr", 
            "password": "user123", 
            "role": "user", 
            "full_name": "Utilisateur Test",
            "is_active": True
        },
        {
            "email": "observer@ecotrack.fr",
            "password": "observer123", 
            "role": "user",
            "full_name": "Observateur Environnement",
            "is_active": True
        },
    ]
    
    users_created = []
    for user_data in users_data:
        # Vérifier si l'utilisateur existe déjà
        existing_user = db.query(User).filter(User.email == user_data["email"]).first()
        if not existing_user:
            user = User(
                email=user_data["email"],
                hashed_password=hash_password(user_data["password"]),
                role=user_data["role"],
                full_name=user_data["full_name"],
                is_active=user_data["is_active"]
            )
            db.add(user)
            users_created.append(user_data["email"])
    
    db.commit()
    print(f"✅ {len(users_created)} utilisateurs créés: {', '.join(users_created)}")
    return users_created

def display_summary(db, zones_count, indicators_count, users_count):
    """Affiche un résumé des données créées"""
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ DES DONNÉES CRÉÉES")
    print("=" * 60)
    
    # Compter les données réelles
    actual_zones = db.query(Zone).count()
    actual_indicators = db.query(Indicator).count() 
    actual_users = db.query(User).count()
    
    print(f"🗺️  Zones géographiques: {actual_zones}")
    print(f"📊 Indicateurs environnementaux: {actual_indicators}")
    print(f"👥 Utilisateurs: {actual_users}")
    
    print("\n🔐 IDENTIFIANTS DE TEST:")
    print("   Admin:    email=admin@ecotrack.fr    password=admin123")
    print("   User:     email=user@ecotrack.fr     password=user123") 
    print("   Observer: email=observer@ecotrack.fr password=observer123")
    
    print("\n🌐 URLS DE TEST:")
    print("   📚 Documentation API: http://localhost:8000/docs")
    print("   🚀 API:              http://localhost:8000/api/v1")
    print("   📊 Frontend:         http://localhost:3000")
    
    print("\n🎉 DONNÉES DE TEST PRÊTES !")

def main():
    """Fonction principale"""
    print("🚀 DÉMARRAGE DE L'INITIALISATION...")
    
    db = SessionLocal()
    
    try:
        # 1. Créer les tables
        create_tables()
        
        # 2. Créer les zones
        zones = create_test_zones(db)
        
        # 3. Créer les indicateurs  
        indicators_count = create_test_indicators(db, zones)
        
        # 4. Créer les utilisateurs
        users_created = create_test_users(db)
        
        # 5. Afficher le résumé
        display_summary(db, len(zones), indicators_count, len(users_created))
        
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()