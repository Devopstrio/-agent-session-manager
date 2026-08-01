import os
from pydantic import BaseModel

class SessionSettings(BaseModel):
    app_name: str = "Enterprise Agent Session Manager"
    environment: str = os.getenv("ENVIRONMENT", "production")
    port: int = int(os.getenv("PORT", "8080"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    session_ttl_seconds: int = int(os.getenv("SESSION_TTL_SECONDS", "3600"))
