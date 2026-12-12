
from fastapi import APIRouter

from featurely.config.dependencies import FlagsServiceDep
from featurely.schemas.flags import FlagResponse, FlagCreate

flags_router = APIRouter(prefix="/flags", tags=["Flags"])

@flags_router.get("", response_model=list[FlagResponse])
async def get_flags(flags_service: FlagsServiceDep):
        return await flags_service.get_flags()

@flags_router.post("", response_model=FlagResponse)
async def create_flag(flags_service: FlagsServiceDep, payload: FlagCreate):
        return await flags_service.create_flag(payload)