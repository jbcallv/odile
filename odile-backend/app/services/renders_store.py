from app.clients import supabase_client


def saved_renders(analysis_id: str, occasion: str) -> list[dict]:
    result = (
        supabase_client()
        .table("look_renders")
        .select("region, path, box")
        .eq("analysis_id", analysis_id)
        .eq("occasion", occasion)
        .execute()
    )
    return result.data


def save_render(user_id: str, analysis_id: str, occasion: str, region: str, path: str, box: list[float] | None) -> None:
    row = {"user_id": user_id, "analysis_id": analysis_id, "occasion": occasion, "region": region, "path": path, "box": box}
    supabase_client().table("look_renders").upsert(row, on_conflict="analysis_id,occasion,region").execute()
