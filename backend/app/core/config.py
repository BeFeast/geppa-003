from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

    PROJECT_NAME: str = "geppa-003"
    API_V1_PREFIX: str = "/api/v1"

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://geppa-003:XDsexG9w7B7ZNcqs@10.10.0.13:5432/geppa-003"

    # Redis
    REDIS_URL: str = "redis://10.10.0.13:6379/3"

    # Security
    SECRET_KEY: str = "8cf6d85aa94b51e2bf06e1b470a818c3e97d6b124386fe56113193e686a28b47"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS
    CORS_ORIGINS: list[str] = [
        "http://10.10.0.13:2902",  # Development (IP)
        "http://10.10.0.13:3002",      # Deployed (IP fallback)
        "https://geppa-003.oklabs.uk",       # Deployed (domain)
    ]

    # Google OAuth
    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GOOGLE_REDIRECT_URI: str = "https://geppa-003-api.oklabs.uk/api/v1/auth/callback"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
