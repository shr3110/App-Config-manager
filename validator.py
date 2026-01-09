from core.settings import AppSettings

def validate(settings: AppSettings):
    if not settings.app_name:
        raise ValueError("APP_NAME cannot be empty")

    if settings.port < 1024 or settings.port > 65535:
        raise ValueError("PORT must be between 1024 and 65535")
