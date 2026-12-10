from app.config import get_settings
from app.services.orders_store import has_paid_order
from app.services.renders_store import rendered_occasions


def look_is_locked(user_id: str, analysis_id: str, occasion: str) -> bool:
    settings = get_settings()
    if not settings.trial_enforced or has_paid_order(user_id):
        return False
    unlocked = rendered_occasions(analysis_id)
    return occasion not in unlocked and len(unlocked) >= settings.free_looks
