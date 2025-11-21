# Setup

1. Create virtualenv: `python -m venv .venv && source .venv/bin/activate`
2. Install: `pip install -r requirements/dev.txt`
3. Initialize DB: `python scripts/init_db.py`
4. Run: `uvicorn app.main:app --reload`
