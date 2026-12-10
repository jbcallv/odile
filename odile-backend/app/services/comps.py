from app.clients import supabase_client


def user_email(user_id: str) -> str:
    response = supabase_client().auth.admin.get_user_by_id(user_id)
    return (response.user.email or "").lower() if response and response.user else ""


def is_comped(user_id: str) -> bool:
    email = user_email(user_id)
    if not email:
        return False
    result = supabase_client().table("comped_emails").select("email").eq("email", email).limit(1).execute()
    return bool(result.data)
