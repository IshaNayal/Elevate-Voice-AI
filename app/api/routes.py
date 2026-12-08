import logging

logger = logging.getLogger("elevatevoice")
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def root():
    logger.info("Homepage endpoint accessed")

    return {
        "message": "Welcome to ElevateVoice AI",
        "status": "running"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ElevateVoice AI"
    }


@router.get("/api/v1/status")
def api_status():
    return {
        "project": "ElevateVoice AI",
        "version": "1.0.0",
        "status": "operational",
        "environment": "development"
    }