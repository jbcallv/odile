from app.clients import supabase_client
from app.config import get_settings


def saved_renders(analysis_id: str, occasion: str) -> list[dict]:
    result = (
        supabase_client()
        .table("look_renders")
        .select("region, path, box, details")
        .eq("analysis_id", analysis_id)
        .eq("occasion", occasion)
        .eq("version", get_settings().render_version)
        .execute()
    )
    return result.data


def save_render(
    user_id: str, analysis_id: str, occasion: str, region: str, path: str, box: list[float] | None, details: dict | None = None
) -> None:
    row = {
        "user_id": user_id,
        "analysis_id": analysis_id,
        "occasion": occasion,
        "region": region,
        "path": path,
        "box": box,
        "version": get_settings().render_version,
        "details": details,
    }
    supabase_client().table("look_renders").upsert(row, on_conflict="analysis_id,occasion,region").execute()


def rendered_occasions(analysis_id: str) -> set[str]:
    result = (
        supabase_client()
        .table("look_renders")
        .select("occasion")
        .eq("analysis_id", analysis_id)
        .eq("region", "full")
        .eq("version", get_settings().render_version)
        .execute()
    )
    return {row["occasion"] for row in result.data}


def saved_full_renders(analysis_id: str) -> list[dict]:
    result = (
        supabase_client()
        .table("look_renders")
        .select("occasion, path")
        .eq("analysis_id", analysis_id)
        .eq("region", "full")
        .eq("version", get_settings().render_version)
        .execute()
    )
    return result.data


def mark_attempt_shown(analysis_id: str, occasion: str, attempt: int, run_tag: str) -> None:
    (
        supabase_client()
        .table("render_attempts")
        .update({"shown": True})
        .eq("analysis_id", analysis_id)
        .eq("occasion", occasion)
        .eq("attempt", attempt)
        .like("path", f"%{run_tag}%")
        .execute()
    )


def save_attempt(user_id: str, analysis_id: str, occasion: str, entry: dict, path: str, plan: dict) -> None:
    row = {
        "user_id": user_id,
        "analysis_id": analysis_id,
        "occasion": occasion,
        "version": get_settings().render_version,
        "attempt": entry["attempt"],
        "path": path,
        "correction": entry["correction"] or None,
        "plan": plan,
        "review": entry["review"],
        "shown": False,
    }
    supabase_client().table("render_attempts").insert(row).execute()
