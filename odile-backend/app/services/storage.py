from app.clients import supabase_client

SIGNED_URL_SECONDS = 3600


def upload_jpeg(bucket: str, path: str, data: bytes, cache_seconds: int = 3600) -> str:
    options = {"content-type": "image/jpeg", "upsert": "true", "cache-control": str(cache_seconds)}
    supabase_client().storage.from_(bucket).upload(path, data, options)
    return path


def signed_url(bucket: str, path: str) -> str:
    return supabase_client().storage.from_(bucket).create_signed_url(path, SIGNED_URL_SECONDS)["signedUrl"]


def public_url(bucket: str, path: str) -> str:
    return supabase_client().storage.from_(bucket).get_public_url(path)


def download_file(bucket: str, path: str) -> bytes | None:
    try:
        return supabase_client().storage.from_(bucket).download(path)
    except Exception:
        return None
