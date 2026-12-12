from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from featurely.config.database import get_session_factory
from featurely.repositories.flags_repository import FlagsRepository
from featurely.repositories.uow import UnitOfWork
from featurely.services.flags_service import FlagsService


async def get_unit_of_work(session_factory: Annotated[async_sessionmaker[AsyncSession], Depends(get_session_factory)]):
    async with UnitOfWork(session_factory) as uow:
        yield uow

async def get_flag_repository(uow: Annotated[UnitOfWork, Depends(get_unit_of_work)]):
    assert uow.session is not None
    return FlagsRepository(uow.session)

async def get_flags_service(flag_repo: Annotated[FlagsRepository, Depends(get_flag_repository)]):
    return FlagsService(flag_repo)

FlagsServiceDep = Annotated[FlagsService, Depends(get_flags_service)]