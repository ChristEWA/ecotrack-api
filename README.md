# EcoTrack
 EcoTrack API (FastAPI, SQLAlchemy)

Run locally:
1. pip install -r requirements/dev.txt
2. python scripts/init_db.py
3. uvicorn app.main:app --reload

# EcoTrack API

API complète pour le suivi d'indicateurs environnementaux avec interface frontend.

## 🚀 Fonctionnalités

- **Authentification** JWT
- **Gestion des utilisateurs**
- **Indicateurs environnementaux**
- **Zones géographiques**
- **Tableau de bord statistique**
- **Interface frontend intégrée**

## 🛠️ Installation

### Développement local

```bash
# Cloner le projet
git clone https://github.com/votre-username/ecotrack-api.git
cd ecotrack-api

# Environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Installation des dépendances
pip install -r requirements/base.txt
pip install -r requirements/dev.txt

# Configuration
cp .env.example .env
# Éditer .env avec vos configurations

# Base de données
python scripts/init_db.py
alembic upgrade head

# Lancer l'application
uvicorn app.main:app --reload
