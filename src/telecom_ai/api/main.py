
from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI

from telecom_ai.api.routes import router
from telecom_ai.core.config import settings
from telecom_ai.core.logging import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    logger = structlog.get_logger()
    logger.info("application_started", app_name=settings.app_name)

    yield

    logger.info("application_shutdown")


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Enterprise Telecom Agentic AI Intelligence Platform",
    lifespan=lifespan,
)

app.include_router(router)

@app.get("/")
async def root():
    return {
        "application": settings.app_name,
        "environment": settings.app_env,
        "status": "running",
    }


@app.get("/health/live")
async def liveness():
    return {"status": "alive"}


@app.get("/health/ready")
async def readiness():
    return {"status": "ready"}
