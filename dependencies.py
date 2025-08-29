# dependencies.py
from core.db import SessionLocal

def get_db_connection():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

        
