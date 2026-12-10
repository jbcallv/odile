import logging
import os
import threading
import time
import urllib.request

from app.services.jobs import busy

logger = logging.getLogger("odile.keepalive")

PING_SECONDS = 240


def own_url() -> str | None:
    base = os.environ.get("RENDER_EXTERNAL_URL")
    return f"{base}/health" if base else None


def ping(url: str) -> None:
    try:
        urllib.request.urlopen(url, timeout=20).read()
    except Exception:
        logger.warning("keepalive ping failed")


def keep_awake_forever() -> None:
    url = own_url()
    if not url:
        return
    while True:
        time.sleep(PING_SECONDS)
        if busy():
            ping(url)


def keepalive_in_background() -> None:
    threading.Thread(target=keep_awake_forever, daemon=True).start()
