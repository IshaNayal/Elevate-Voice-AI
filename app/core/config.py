from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "ElevateVoice AI"
    APP_ENV: str = "development"
    DEBUG: bool = True

    HOST: str = "127.0.0.1"
    PORT: int = 8000

    GEMINI_API_KEY: str = ""
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE_NUMBER: str = ""

    DATABASE_URL: str = ""
    REDIS_URL: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )


settings = Settings()


## Iska kaam kya hai?
##- BaseSettings: Environment variables ##automatically read karega.
##- .env: Actual API keys aur configuration yahan ##rakhenge.
##- settings: Application mein kahin se bhi ## configuration access kar sakte hain.
## - API keys ko code mein hardcode nahi karna padega.