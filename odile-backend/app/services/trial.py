from app.config import get_settings
from app.models import LookAccess
from app.services.jobs import started_occasions
from app.services.orders_store import has_paid_order, purchased_occasions
from app.services.portrait import portrait_url
from app.services.renders_store import rendered_occasions, saved_full_renders
from app.services.storage import signed_url


def look_is_locked(user_id: str, analysis_id: str, occasion: str) -> bool:
    settings = get_settings()
    if not settings.trial_enforced or has_paid_order(user_id):
        return False
    purchased = purchased_occasions(user_id, analysis_id)
    free_used = (rendered_occasions(analysis_id) | started_occasions(analysis_id)) - purchased
    return occasion not in free_used | purchased and len(free_used) >= settings.free_looks


def look_access(user_id: str, analysis_id: str) -> LookAccess:
    settings = get_settings()
    rows = saved_full_renders(analysis_id)
    paid = has_paid_order(user_id) or not settings.trial_enforced
    return LookAccess(
        portrait_url=portrait_url(user_id, analysis_id),
        paid=paid,
        free_looks=settings.free_looks,
        unlocked=list(dict.fromkeys([row["occasion"] for row in rows] + sorted(started_occasions(analysis_id)))),
        purchased=sorted(purchased_occasions(user_id, analysis_id)),
        look_price_cents=settings.look_price_cents,
        renders={row["occasion"]: signed_url(settings.render_bucket, row["path"]) for row in rows},
    )
