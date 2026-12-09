from app.services.gemini_service import gemini_service

response = gemini_service.generate_response(
    "Introduce yourself as ElevateVoice AI in one sentence."
)

print("\nGemini Response:")
print(response)