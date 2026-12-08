from fastapi import FastAPI

from app.core.logging import setup_logging
from app.core.config import settings
from app.api.routes import router

logger = setup_logging()

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Multilingual AI Voice Sales & Lead Qualification Agent",
    version="1.0.0",
    debug=settings.DEBUG
)

app.include_router(router)