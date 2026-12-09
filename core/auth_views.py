import hashlib
import hmac
import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from core.forms import SignupForm, SiteAuthenticationForm
from core.models import Category, TelegramAccount, TelegramLinkToken
from core.telegram import send_telegram_message, telegram_is_configured


OTP_LIFETIME_SECONDS = 300
OTP_RESEND_SECONDS = 45
OTP_MAX_ATTEMPTS = 5


def _otp_digest(code):
    value = f"{settings.SECRET_KEY}:1news-login-otp:{code}"
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _clear_otp_session(request):
    for key in (
        "otp_user_id", "otp_digest", "otp_expires_at",
        "otp_sent_at", "otp_attempts", "otp_next_url",
    ):
        request.session.pop(key, None)


def _safe_next_url(request, candidate):
    if candidate and url_has_allowed_host_and_scheme(
        candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return None


def _send_new_otp(request, user, telegram_account):
    code = f"{secrets.randbelow(1_000_000):06d}"
    message = (
        "1news.uz hisobingizga kirish kodi: "
        f"{code}\n\nKod 5 daqiqa amal qiladi. Uni hech kimga bermang."
    )
    if not send_telegram_message(telegram_account.chat_id, message):
        return False

    now = int(timezone.now().timestamp())
    request.session["otp_user_id"] = user.pk
    request.session["otp_digest"] = _otp_digest(code)
    request.session["otp_expires_at"] = now + OTP_LIFETIME_SECONDS
    request.session["otp_sent_at"] = now
    request.session["otp_attempts"] = 0
    request.session.modified = True
    return True


def signup(request):
    if request.user.is_authenticated:
        return redirect("profile")

    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Hisobingiz yaratildi. Endi Telegram hisobingizni ulang.")
        return redirect("profile")

    return render(request, "registration/signup.html", {
        "form": form,
        "categories": Category.objects.filter(is_menu=True),
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect("profile")

    form = SiteAuthenticationForm(request=request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        next_url = _safe_next_url(request, request.POST.get("next") or request.GET.get("next"))
        telegram_account = TelegramAccount.objects.filter(user=user).first()

        # First sign-in lets an existing user open the profile and link Telegram.
        if telegram_account is None:
            login(request, user)
            messages.warning(
                request,
                "Telegram hali ulanmagan. Shaxsiy kabinetdan Telegram botni ulang; "
                "keyingi kirishlarda OTP kodi Telegram orqali yuboriladi.",
            )
            return redirect(next_url or "profile")

        _clear_otp_session(request)
        request.session["otp_next_url"] = next_url or ""
        if not _send_new_otp(request, user, telegram_account):
            _clear_otp_session(request)
            messages.error(
                request,
                "Telegram botga kod yuborilmadi. Bot ishlayotganini tekshiring va qayta urinib ko'ring.",
            )
            return render(request, "registration/login.html", {
                "form": form,
                "categories": Category.objects.filter(is_menu=True),
            })
        messages.info(request, "Tasdiqlash kodi Telegram botingizga yuborildi.")
        return redirect("verify_otp")

    return render(request, "registration/login.html", {
        "form": form,
        "categories": Category.objects.filter(is_menu=True),
        "next": request.GET.get("next", ""),
    })


def verify_telegram_otp(request):
    user_id = request.session.get("otp_user_id")
    if not user_id:
        return redirect("login")

    from django.contrib.auth import get_user_model
    user = get_user_model().objects.filter(pk=user_id, is_active=True).first()
    if user is None:
        _clear_otp_session(request)
        messages.error(request, "Kirish sessiyasi tugadi. Qayta kiring.")
        return redirect("login")

    now = int(timezone.now().timestamp())
    if now > int(request.session.get("otp_expires_at", 0)):
        _clear_otp_session(request)
        messages.error(request, "OTP kodining muddati tugadi. Qayta kiring.")
        return redirect("login")

    if request.method == "POST":
        action = request.POST.get("action", "verify")
        telegram_account = TelegramAccount.objects.filter(user=user).first()
        if telegram_account is None:
            _clear_otp_session(request)
            messages.error(request, "Telegram hisobi uzilgan. Qayta login qiling va Telegramni ulang.")
            return redirect("login")

        if action == "resend":
            last_sent = int(request.session.get("otp_sent_at", 0))
            if now - last_sent < OTP_RESEND_SECONDS:
                messages.warning(request, "Yangi kod so'rashdan oldin biroz kuting.")
            elif _send_new_otp(request, user, telegram_account):
                messages.success(request, "Yangi OTP kodi Telegram botga yuborildi.")
                return redirect("verify_otp")
            else:
                messages.error(request, "Telegram botga kod yuborilmadi. Keyinroq qayta urinib ko'ring.")
        else:
            attempts = int(request.session.get("otp_attempts", 0))
            if attempts >= OTP_MAX_ATTEMPTS:
                _clear_otp_session(request)
                messages.error(request, "Urinishlar soni tugadi. Qayta login qiling.")
                return redirect("login")

            code = request.POST.get("code", "").strip()
            if len(code) == 6 and code.isdigit() and hmac.compare_digest(
                request.session.get("otp_digest", ""),
                _otp_digest(code),
            ):
                next_url = request.session.get("otp_next_url", "")
                _clear_otp_session(request)
                login(request, user)
                messages.success(request, "Telegram orqali tasdiqlandi. Xush kelibsiz!")
                return redirect(next_url) if _safe_next_url(request, next_url) else redirect("profile")

            request.session["otp_attempts"] = attempts + 1
            request.session.modified = True
            remaining = OTP_MAX_ATTEMPTS - attempts - 1
            if remaining <= 0:
                _clear_otp_session(request)
                messages.error(request, "OTP kodi noto'g'ri. Urinishlar tugadi, qayta login qiling.")
                return redirect("login")
            messages.error(request, f"Kod noto'g'ri. Qolgan urinishlar: {remaining}.")

    return render(request, "registration/otp.html", {
        "categories": Category.objects.filter(is_menu=True),
        "expires_in": OTP_LIFETIME_SECONDS,
    })


@login_required
@require_POST
def link_telegram(request):
    if not telegram_is_configured():
        messages.error(
            request,
            "Telegram bot hali sozlanmagan. Loyiha papkasidagi .env faylga bot tokeni va username kiriting.",
        )
        return redirect("profile")

    raw_token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(raw_token.encode("utf-8")).hexdigest()
    now = timezone.now()
    TelegramLinkToken.objects.filter(user=request.user, used_at__isnull=True).delete()
    TelegramLinkToken.objects.create(
        user=request.user,
        token_hash=token_hash,
        expires_at=now + timedelta(minutes=10),
    )
    bot_username = settings.TELEGRAM_BOT_USERNAME
    return redirect(f"https://t.me/{bot_username}?start={raw_token}")


@login_required
def profile(request):
    telegram_account = TelegramAccount.objects.filter(user=request.user).first()
    return render(request, "registration/profile.html", {
        "categories": Category.objects.filter(is_menu=True),
        "telegram_account": telegram_account,
        "telegram_is_configured": telegram_is_configured(),
        "telegram_bot_username": settings.TELEGRAM_BOT_USERNAME,
    })
