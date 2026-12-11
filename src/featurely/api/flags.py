from typing import List
from featurely.services.flags_service import FlagsService
from featurely.repositories.uow import UnitOfWork
from featurely.config.database import DbSession
from featurely.schemas.flags import FlagResponse
from fastapi.responses import JSONResponse
from fastapi import APIRouter, status

flags_router = APIRouter(prefix="/flags", tags=["Flags"])


@flags_router.get("", response_model=List[FlagResponse])
async def get_flags():

    async with UnitOfWork() as uow:
        assert uow.session is not None
        flags_service = FlagsService(uow.session)
        return await flags_service.get_flags()
