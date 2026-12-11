from sqlalchemy.orm import DeclarativeBase
from fastapi import Depends
from typing import Annotated
from sqlalchemy.ext.asyncio.session import AsyncSession
from featurely.config.settings import get_settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncEngine

_engine: AsyncEngine | None = None
_session_factory: async_sessionmaker[AsyncSession] | None = None


class Base(DeclarativeBase):
    pass


def get_engine():
    global _engine
    if _engine is None:
        url = get_settings().DATABASE_URL
        if url.startswith("cloudflare_d1"):
            # D1 is reached over its REST API (HTTP connections, no
            # pooling). It also has no transactions: each statement
            # auto-commits, so UnitOfWork commit/rollback are no-ops
            # at the database level.
            _engine = create_async_engine(url)
        else:
            _engine = create_async_engine(
                url,
                pool_pre_ping=True,
                pool_recycle=1800,
                pool_size=10,
                max_overflow=5,
            )
    return _engine


def get_session_factory() -> async_sessionmaker[AsyncSession]:
    global _session_factory

    if _session_factory is None:
        _session_factory = async_sessionmaker(
            bind=get_engine(),
            expire_on_commit=False,
        )

    return _session_factory


async def get_db_session():
    session_factory = get_session_factory()
    async with session_factory() as session:
        yield session


DbSession = Annotated[AsyncSession, Depends(get_db_session)]
