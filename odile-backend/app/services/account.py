import logging

from app.clients import supabase_client
from app.config import get_settings

logger = logging.getLogger("odile.account")

USER_TABLES = ("render_attempts", "look_renders", "benchmark_renders", "benchmark_analyses", "analyses")
LIST_LIMIT = 1000


def stored_files(bucket: str, folder: str) -> list[str]:
    entries = supabase_client().storage.from_(bucket).list(folder, {"limit": LIST_LIMIT})
    files = []
    for entry in entries:
        path = f"{folder}/{entry['name']}"
        files += [path] if entry.get("id") else stored_files(bucket, path)
    return files


def delete_files(bucket: str, user_id: str) -> None:
    files = stored_files(bucket, user_id)
    for start in range(0, len(files), 100):
        supabase_client().storage.from_(bucket).remove(files[start : start + 100])


def delete_rows(user_id: str) -> None:
    for table in USER_TABLES:
        supabase_client().table(table).delete().eq("user_id", user_id).execute()


def delete_account(user_id: str) -> None:
    settings = get_settings()
    for bucket in (settings.selfie_bucket, settings.render_bucket):
        delete_files(bucket, user_id)
    delete_rows(user_id)
    supabase_client().auth.admin.delete_user(user_id)
    logger.warning("account %s deleted", user_id)
