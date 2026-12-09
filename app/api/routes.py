from twilio.rest import Client
from app.core.config import settings
from fastapi import HTTPException
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse
from app.services.voice_agent import voice_agent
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
    
    
@router.get("/api/v1/voice/status")
def voice_status():
    return voice_agent.get_status()


@router.post("/api/v1/voice/twiml")
async def voice_webhook():
    response = VoiceResponse()

    response.say(
        "Hello! Welcome to ElevateVoice AI. "
        "I am your AI sales assistant.",
        language="en-IN"
    )

    return Response(
        content=str(response),
        media_type="application/xml"
    )


@router.post("/api/v1/voice/dial")
async def dial_customer(to_number: str):

    try:
        client = Client(
            settings.TWILIO_ACCOUNT_SID,
            settings.TWILIO_AUTH_TOKEN
        )

        call = client.calls.create(
            to=to_number,
            from_=settings.TWILIO_PHONE_NUMBER,
            url="https://flashy-creme-reopen.ngrok-free.dev/api/v1/voice/twiml",
            method="POST"
        )

        logger.info(f"Outbound call initiated: {call.sid}")

        return {
            "status": "success",
            "message": "Outbound call initiated",
            "call_sid": call.sid
        }

    except Exception as e:
        logger.error(f"Call failed: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Unable to initiate outbound call"
        )
