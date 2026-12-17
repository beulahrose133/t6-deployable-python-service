"""T3 – Database-backed service (SQLite by default, PostgreSQL via DATABASE_URL)."""
import logging
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from .config import settings
from .database import Base, engine
from .routers import tasks

logging.basicConfig(level=settings.LOG_LEVEL, format="%(asctime)s %(levelname)s %(name)s: %(message)s")


@asynccontextmanager
async def lifespan(_: FastAPI):
    os.makedirs("data", exist_ok=True)
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Database-backed Task Service", version="1.0.0", lifespan=lifespan)
app.include_router(tasks.router)


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok"}
