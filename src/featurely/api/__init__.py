from featurely.api.flags import flags_router
from fastapi import APIRouter

v1Router = APIRouter(prefix="/v1")

v1Router.include_router(flags_router)
