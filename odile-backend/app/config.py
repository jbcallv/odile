from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    supabase_url: str
    supabase_secret_key: str
    anthropic_api_key: str
    anthropic_model: str = "claude-sonnet-5-5"
    stripe_secret_key: str
    stripe_webhook_secret: str
    frontend_url: str = "http://localhost:5173"
    designed_price_cents: int = 5900
    consultation_price_cents: int = 14900
    currency: str = "usd"
    selfie_bucket: str = "selfies"


@lru_cache
def get_settings() -> Settings:
    return Settings()
