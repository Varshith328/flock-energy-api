from fastapi import FastAPI
from app.routers.meters import router

app = FastAPI(
    title="Flock Energy API",
    version="1.0.0"
)

app.include_router(router)