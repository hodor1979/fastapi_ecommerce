from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine

# -----------------------------
# 1. Declarative Base (класс)
# -----------------------------
class Base(DeclarativeBase):
    pass

# -----------------------------
# 2. URLs для движков
# -----------------------------
DATABASE_URL_ASYNC = (
    "postgresql+asyncpg://ecommerce_user:12345678@localhost:5432/ecommerce_db"
)
DATABASE_URL_SYNC = (
    "postgresql+psycopg://ecommerce_user:12345678@localhost:5432/ecommerce_db"
)

# -----------------------------
# 3. ASYNC engine (для FastAPI)
# -----------------------------
async_engine = create_async_engine(
    DATABASE_URL_ASYNC,
    echo=False,
    future=True,
)

async_session_maker = async_sessionmaker(
    async_engine,
    expire_on_commit=False,
    class_=AsyncSession,
)

# -----------------------------
# 4. SYNC engine (для Alembic)
# -----------------------------
sync_engine = create_engine(
    DATABASE_URL_SYNC,
    echo=False,
    future=True,
)



