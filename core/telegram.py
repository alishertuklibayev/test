import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.conf import settings


def telegram_is_configured():
    return bool(
        getattr(settings, "TELEGRAM_BOT_TOKEN", "")
        and getattr(settings, "TELEGRAM_BOT_USERNAME", "")
    )


def telegram_api(method, payload=None, timeout=10):
    token = getattr(settings, "TELEGRAM_BOT_TOKEN", "")
    if not token:
        return None

    body = json.dumps(payload or {}).encode("utf-8")
    request = Request(
        f"https://api.telegram.org/bot{token}/{method}",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            result = json.loads(response.read().decode("utf-8"))
        return result if result.get("ok") else None
    except (HTTPError, URLError, TimeoutError, ValueError, OSError):
        return None


def send_telegram_message(chat_id, text):
    result = telegram_api("sendMessage", {
        "chat_id": int(chat_id),
        "text": text,
    })
    return bool(result and result.get("ok"))
