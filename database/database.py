from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from pathlib import Path

# Datenbankverzeichnis anlegen
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

# SQLite-Datenbank
DATABASE_URL = f"sqlite:///{DATA_DIR / 'portfolio.db'}"

# Engine
engine = create_engine(
    DATABASE_URL,
    echo=False,
    future=True
)

# Session
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Basisklasse für alle Tabellen
Base = declarative_base()