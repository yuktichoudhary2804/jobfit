import os
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase

# Uses a local SQLite file unless DATABASE_URL is set, as it should be in production.
DATABASE_URL = os.getenv("DATABASE_URL") or "sqlite:///./jobfit.db"

# Hosts give postgres:// or postgresql:// URLs; SQLAlchemy needs the driver name too.
for prefix in ("postgres://", "postgresql://"):
    if DATABASE_URL.startswith(prefix):
        DATABASE_URL = "postgresql+psycopg://" + DATABASE_URL.removeprefix(prefix)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

def get_db() -> Iterator[Session]:
    with SessionLocal() as db:
        yield db

DbSession = Annotated[Session, Depends(get_db)]