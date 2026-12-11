from featurely.api import v1Router
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def health_check():
    return "Healthy"


app.include_router(v1Router)
