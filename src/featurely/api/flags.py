from fastapi.responses import JSONResponse
from fastapi import APIRouter, status 

flags_router = APIRouter(prefix="/flags", tags=["Flags"])

@flags_router.get("/")
def get_flags():
    return JSONResponse(status_code=status.HTTP_200_OK, content="Flags fetched!")
