from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from featurely.api.v1 import v1Router

app = FastAPI()

ALLOWED_ORIGINS = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return "Healthy"


app.include_router(v1Router)
