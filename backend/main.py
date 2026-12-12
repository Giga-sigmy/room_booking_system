from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlalchemy import text

import models
from connectors.database import engine, get_db
from floor_plans import router as floor_plans_router
from rooms import router as rooms_router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    try:
        models.Base.metadata.create_all(bind=engine)
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except Exception as exc:
        raise RuntimeError(f"Failed to initialize the database: {exc}") from exc
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(rooms_router)
app.include_router(floor_plans_router)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/health/db")
def database_health(db=Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "connected"}