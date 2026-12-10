import logging
import threading
import time
from collections.abc import Callable
from typing import TypeVar

logger = logging.getLogger("odile.capacity")

CREDIT_COOLDOWN = 600
BUSY_COOLDOWN = 60
CREDIT_MARKERS = ("prepayment", "credit balance", "billing")
BUSY_MARKERS = ("resource_exhausted", "quota", "rate limit", "overloaded")
CREDIT_STATUSES = {402}
BUSY_STATUSES = {429, 529}

T = TypeVar("T")
guard = threading.Lock()
paused_until = 0.0


class OutOfCredits(Exception):
    pass


def status_of(error: Exception) -> int | None:
    for name in ("status_code", "code", "status"):
        value = getattr(error, name, None)
        if isinstance(value, int):
            return value
    return None


def cooldown_for(error: Exception) -> int:
    text = str(error).lower()
    if status_of(error) in CREDIT_STATUSES or any(marker in text for marker in CREDIT_MARKERS):
        return CREDIT_COOLDOWN
    if status_of(error) in BUSY_STATUSES or any(marker in text for marker in BUSY_MARKERS):
        return BUSY_COOLDOWN
    return 0


def pause(error: Exception, seconds: int) -> None:
    global paused_until
    with guard:
        paused_until = max(paused_until, time.time() + seconds)
    logger.critical("model provider out of credits or rate limited, pausing new work for %ss: %s", seconds, str(error)[:300])


def has_capacity() -> bool:
    with guard:
        return time.time() >= paused_until


def guarded(call: Callable[[], T]) -> T:
    if not has_capacity():
        raise OutOfCredits("paused")
    try:
        return call()
    except Exception as error:
        seconds = cooldown_for(error)
        if seconds:
            pause(error, seconds)
            raise OutOfCredits(str(error)) from error
        raise
