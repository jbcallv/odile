from functools import lru_cache

import stripe
from anthropic import Anthropic
from google import genai
from supabase import Client, create_client

from app.config import get_settings


@lru_cache
def supabase_client() -> Client:
    settings = get_settings()
    return create_client(settings.supabase_url, settings.supabase_secret_key)


@lru_cache
def anthropic_client() -> Anthropic:
    return Anthropic(api_key=get_settings().anthropic_api_key)


@lru_cache
def gemini_client() -> genai.Client:
    return genai.Client(api_key=get_settings().gemini_api_key)


def stripe_api():
    stripe.api_key = get_settings().stripe_secret_key
    return stripe
