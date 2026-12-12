from fastapi import APIRouter

from .flags import flags_router

v1Router = APIRouter(prefix="/v1")

v1Router.include_router(flags_router)
