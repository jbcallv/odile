from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    supabase_url: str
    supabase_secret_key: str
    anthropic_api_key: str
    anthropic_model: str = "claude-sonnet-5-5"
    gemini_api_key: str = ""
    gemini_image_model: str = "gemini-3-pro-image"
    render_size: str = "2K"
    portrait_size: str = "2K"
    look_size: str = "4K"
    likeness_limit: float = 38.0
    face_likeness_limit: float = 15.0
    render_version: int = 18
    portrait_version: int = 16
    trial_enforced: bool = True
    free_looks: int = 1
    stripe_secret_key: str
    stripe_webhook_secret: str
    frontend_url: str = "http://localhost:5173"
    look_price_cents: int = 499
    designed_price_cents: int = 14900
    consultation_price_cents: int = 39900
    currency: str = "usd"
    selfie_bucket: str = "selfies"
    render_bucket: str = "renders"
    site_bucket: str = "site"
    seed_site_photos: bool = True
    site_photos_regenerate: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
