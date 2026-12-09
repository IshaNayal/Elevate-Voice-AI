from twilio.rest import Client
from app.core.config import settings

client = Client(
    settings.TWILIO_ACCOUNT_SID,
    settings.TWILIO_AUTH_TOKEN
)

account = client.api.accounts(settings.TWILIO_ACCOUNT_SID).fetch()

print("Twilio Connection Successful!")
print("Account Status:", account.status)
print("Account Name:", account.friendly_name)