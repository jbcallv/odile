import logging
import threading
from collections.abc import Callable

from app.services.capacity import OutOfCredits

logger = logging.getLogger("odile.jobs")

running: set[str] = set()
failed: set[str] = set()
paused: set[str] = set()
guard = threading.Lock()


def job_state(key: str) -> str | None:
    with guard:
        if key in running:
            return "pending"
        if key in failed:
            return "failed"
        if key in paused:
            return "busy"
    return None


extra_work = 0


def busy() -> bool:
    with guard:
        return bool(running) or extra_work > 0


def hold_awake(delta: int) -> None:
    global extra_work
    with guard:
        extra_work += delta


def started_occasions(analysis_id: str) -> set[str]:
    prefix = f"{analysis_id}:"
    with guard:
        keys = running | failed
    return {key[len(prefix):] for key in keys if key.startswith(prefix) and not key.endswith(":portrait")}


def run_job(key: str, work: Callable[[], bool]) -> None:
    out_of_credits = False
    try:
        succeeded = work()
    except OutOfCredits:
        logger.warning("job %s paused, model provider has no capacity", key)
        succeeded, out_of_credits = False, True
    except Exception:
        logger.exception("job %s failed", key)
        succeeded = False
    with guard:
        running.discard(key)
        if out_of_credits:
            paused.add(key)
        elif not succeeded:
            failed.add(key)


def start_job(key: str, work: Callable[[], bool]) -> bool:
    with guard:
        if key in running:
            return False
        running.add(key)
        failed.discard(key)
        paused.discard(key)
    threading.Thread(target=run_job, args=(key, work), daemon=True).start()
    return True
