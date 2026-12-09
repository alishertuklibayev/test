"""Run the 1news.uz Telegram bot locally: python run_telegram_bot.py"""
import hashlib
import os
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "src.settings")

import django  # noqa: E402
django.setup()

from django.conf import settings  # noqa: E402
from django.db import IntegrityError, transaction  # noqa: E402
from django.utils import timezone  # noqa: E402

from core.models import TelegramAccount, TelegramLinkToken  # noqa: E402
from core.telegram import telegram_api  # noqa: E402


def send_text(chat_id, text):
    telegram_api("sendMessage", {"chat_id": chat_id, "text": text})


def handle_message(message):
    chat = message.get("chat") or {}
    chat_id = chat.get("id")
    if not chat_id or chat.get("type") != "private":
        return

    text = (message.get("text") or "").strip()
    if not text:
        return

    command, _, argument = text.partition(" ")
    command = command.split("@", 1)[0].lower()

    if command in ("/help", "/start") and not argument:
        send_text(
            chat_id,
            "1news.uz OTP botiga xush kelibsiz.\n\n"
            "Telegramni ulash uchun 1news.uz saytida hisobingizga kiring, "
            "Shaxsiy kabinet > Telegramni ulash tugmasini bosing, "
            "so'ng shu botga qayting.\n\n"
            "Kirish tasdiqlash kodlari shu bot orqali yuboriladi.",
        )
        return

    if command != "/start":
        send_text(chat_id, "Hisobni ulash uchun saytdagi Telegramni ulash tugmasidan foydalaning.")
        return

    raw_token = argument.strip()
    if not raw_token or len(raw_token) > 100:
        send_text(chat_id, "Ulash havolasi noto'g'ri. Saytdan yangi havola oling.")
        return

    token_hash = hashlib.sha256(raw_token.encode("utf-8")).hexdigest()
    now = timezone.now()

    try:
        with transaction.atomic():
            link = (
                TelegramLinkToken.objects.select_for_update()
                .select_related("user")
                .filter(token_hash=token_hash, used_at__isnull=True)
                .first()
            )
            if link is None or link.expires_at < now:
                send_text(chat_id, "Ulash havolasi eskirgan yoki ishlatilgan. Saytdan yangisini oling.")
                return

            if TelegramAccount.objects.filter(chat_id=chat_id).exclude(user=link.user).exists():
                send_text(chat_id, "Bu Telegram hisobi boshqa 1news.uz foydalanuvchisiga ulangan.")
                return

            account, _ = TelegramAccount.objects.update_or_create(
                user=link.user,
                defaults={
                    "chat_id": chat_id,
                    "telegram_username": (message.get("from") or {}).get("username", "")[:64],
                    "first_name": (message.get("from") or {}).get("first_name", "")[:128],
                },
            )
            link.used_at = now
            link.save(update_fields=["used_at"])

    except IntegrityError:
        send_text(chat_id, "Telegram hisobini ulashda xatolik yuz berdi. Saytdan qayta urinib ko'ring.")
        return

    handle = f"@{account.telegram_username}" if account.telegram_username else "Telegram hisobingiz"
    send_text(
        chat_id,
        f"{handle} 1news.uz hisobingizga muvaffaqiyatli ulandi. ✅\n"
        "Endi saytda login va parol kiritganingizdan so'ng OTP kod shu chatga keladi.",
    )


def main():
    if not settings.TELEGRAM_BOT_TOKEN or not settings.TELEGRAM_BOT_USERNAME:
        raise SystemExit(
            "Telegram sozlanmagan. .env faylga TELEGRAM_BOT_TOKEN va "
            "TELEGRAM_BOT_USERNAME qiymatlarini kiriting."
        )

    # This project uses local polling rather than a public webhook.
    telegram_api("deleteWebhook", {"drop_pending_updates": False})
    print(f"1news.uz Telegram bot ishga tushdi: @{settings.TELEGRAM_BOT_USERNAME}")
    offset = None

    while True:
        payload = {"timeout": 25, "allowed_updates": ["message"]}
        if offset is not None:
            payload["offset"] = offset
        result = telegram_api("getUpdates", payload, timeout=35)
        if not result:
            print("Telegram API bilan aloqa vaqtincha uzildi; qayta urinilmoqda.")
            time.sleep(5)
            continue

        for update in result.get("result", []):
            offset = update.get("update_id", 0) + 1
            try:
                handle_message(update.get("message") or {})
            except Exception as exc:
                # Keep polling if one malformed update fails; do not log OTPs/tokens.
                print(f"Update qayta ishlanmadi: {type(exc).__name__}")

        time.sleep(0.2)


if __name__ == "__main__":
    main()
