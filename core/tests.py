import hashlib
from datetime import timedelta
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import (
    Category,
    Comment,
    Contact,
    New,
    Subscribe,
    TelegramAccount,
    TelegramLinkToken,
)
from run_telegram_bot import handle_message


class NewsWebsiteTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Jamiyat")
        self.user = get_user_model().objects.create_user(
            username="editor",
            password="test-password-123",
        )
        self.news = New.objects.create(
            title="Sinov yangiligi",
            short_desc="Sinov maqolasining qisqa mazmuni.",
            description="Birinchi xatboshi.\nIkkinchi xatboshi.",
            category=self.category,
            author=self.user,
            tags="sinov test",
            source_name="Kun.uz",
            source_url="https://kun.uz/",
        )

    def test_home_page_loads_and_lists_news(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.news.title)

    def test_category_page_loads(self):
        response = self.client.get(self.category.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.news.title)

    def test_search_finds_news(self):
        response = self.client.get(reverse("search"), {"q": "Sinov"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.news.title)

    def test_article_page_and_comment_submission(self):
        response = self.client.get(self.news.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="https://kun.uz/"')
        self.assertEqual(New.objects.get(pk=self.news.pk).view, 1)

        self.client.force_login(self.user)
        response = self.client.post(
            self.news.get_absolute_url(),
            {"text": "Yaxshi maqola."},
        )
        self.assertRedirects(response, self.news.get_absolute_url())
        saved_comment = Comment.objects.get(new=self.news)
        self.assertEqual(saved_comment.author, self.user)
        self.assertEqual(saved_comment.user, self.user.username)
        self.assertEqual(saved_comment.email, "")

    def test_guest_cannot_post_comment(self):
        response = self.client.post(
            self.news.get_absolute_url(),
            {"text": "Mehmon izohi"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse("login") + "?next="))
        self.assertFalse(Comment.objects.filter(new=self.news).exists())

    def test_comment_form_requires_login(self):
        guest_response = self.client.get(self.news.get_absolute_url())
        self.assertContains(guest_response, "Izoh qoldirish uchun saytga kiring")
        self.assertNotContains(guest_response, 'name="text"')

        self.client.force_login(self.user)
        member_response = self.client.get(self.news.get_absolute_url())
        self.assertContains(member_response, 'name="text"')
        self.assertContains(member_response, self.user.username)

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "Ali",
                "email": "ali@example.com",
                "subject": "Taklif",
                "message": "Sayt yaxshi ishlayapti.",
            },
        )
        self.assertRedirects(response, reverse("contact"))
        self.assertEqual(Contact.objects.count(), 1)

    def test_subscription_is_saved(self):
        response = self.client.post(
            reverse("subscribe"),
            {"email": "reader@example.com"},
            HTTP_REFERER=reverse("home"),
        )
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(Subscribe.objects.filter(email="reader@example.com").exists())

    @patch("core.market._weather_for")
    def test_weather_endpoint_returns_selected_city_forecast(self, weather_for):
        weather_for.return_value = {
            "city": "Samarqand",
            "current": {"temperature_2m": 12, "weather_code": 1},
            "daily": {"time": ["2026-12-09"]},
            "stale": False,
        }
        response = self.client.get(reverse("market_data"), {"city": "samarkand"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["weather"]["city"], "Samarqand")
        weather_for.assert_called_once_with("samarkand")


class AuthenticationFlowTests(TestCase):
    def test_signup_creates_user_without_email_and_logs_them_in(self):
        response = self.client.post(reverse("signup"), {
            "username": "reader01",
            "password1": "StrongReaderPass!2026",
            "password2": "StrongReaderPass!2026",
        })
        self.assertRedirects(response, reverse("profile"))
        user = get_user_model().objects.get(username="reader01")
        self.assertEqual(user.email, "")
        self.assertTrue(self.client.session.get("_auth_user_id"))
        self.assertEqual(self.client.get(reverse("profile")).status_code, 200)

    def test_signup_rejects_duplicate_username(self):
        get_user_model().objects.create_user(
            username="existing",
            password="ExistingPass!2026",
        )
        response = self.client.post(reverse("signup"), {
            "username": "existing",
            "password1": "StrongReaderPass!2026",
            "password2": "StrongReaderPass!2026",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertEqual(get_user_model().objects.filter(username="existing").count(), 1)

    def test_login_logout_and_private_profile(self):
        get_user_model().objects.create_user(
            username="member",
            password="MemberLoginPass!2026",
        )
        response = self.client.get(reverse("profile"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

        response = self.client.post(reverse("login"), {
            "username": "member",
            "password": "MemberLoginPass!2026",
        })
        self.assertRedirects(response, reverse("profile"))
        self.assertTrue(self.client.session.get("_auth_user_id"))

        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)


class TelegramOtpTests(TestCase):
    @patch("core.auth_views.send_telegram_message", return_value=True)
    def test_linked_user_must_verify_telegram_otp(self, send_message):
        user = get_user_model().objects.create_user(
            username="telegramuser",
            password="TelegramPass!2026",
        )
        TelegramAccount.objects.create(
            user=user,
            chat_id=123456789,
            telegram_username="telegramuser",
        )

        response = self.client.post(reverse("login"), {
            "username": "telegramuser",
            "password": "TelegramPass!2026",
        })
        self.assertRedirects(response, reverse("verify_otp"))
        self.assertFalse(self.client.session.get("_auth_user_id"))
        self.assertEqual(send_message.call_args.args[0], 123456789)

        sent_text = send_message.call_args.args[1]
        code = sent_text.split(": ", 1)[1][:6]
        response = self.client.post(reverse("verify_otp"), {"code": code})
        self.assertRedirects(response, reverse("profile"))
        self.assertTrue(self.client.session.get("_auth_user_id"))

    @patch("core.auth_views.send_telegram_message", return_value=True)
    def test_otp_rejects_wrong_code(self, send_message):
        user = get_user_model().objects.create_user(
            username="telegramuser2",
            password="TelegramPass!2026",
        )
        TelegramAccount.objects.create(user=user, chat_id=123456790)
        response = self.client.post(reverse("login"), {
            "username": "telegramuser2",
            "password": "TelegramPass!2026",
        })
        self.assertRedirects(response, reverse("verify_otp"))

        response = self.client.post(reverse("verify_otp"), {"code": "000000"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Qolgan urinishlar: 4")
        self.assertFalse(self.client.session.get("_auth_user_id"))

    @override_settings(TELEGRAM_BOT_TOKEN="123:fake-token", TELEGRAM_BOT_USERNAME="onews_test_bot")
    def test_logged_in_user_can_create_one_time_telegram_link(self):
        user = get_user_model().objects.create_user(
            username="linkuser",
            password="TelegramPass!2026",
        )
        self.client.force_login(user)
        response = self.client.post(reverse("link_telegram"))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response["Location"].startswith("https://t.me/onews_test_bot?start="))
        self.assertEqual(TelegramLinkToken.objects.filter(user=user).count(), 1)

    @patch("run_telegram_bot.send_text")
    def test_bot_start_links_telegram_and_consumes_link_token(self, send_text):
        user = get_user_model().objects.create_user(
            username="botlinkuser",
            password="TelegramPass!2026",
        )
        raw_token = "one-time-test-link-token-12345"
        link = TelegramLinkToken.objects.create(
            user=user,
            token_hash=hashlib.sha256(raw_token.encode("utf-8")).hexdigest(),
            expires_at=timezone.now() + timedelta(minutes=5),
        )

        handle_message({
            "chat": {"id": 987654321, "type": "private"},
            "from": {"username": "test_telegram", "first_name": "Test"},
            "text": f"/start {raw_token}",
        })

        account = TelegramAccount.objects.get(user=user)
        self.assertEqual(account.chat_id, 987654321)
        self.assertEqual(account.telegram_username, "test_telegram")
        link.refresh_from_db()
        self.assertIsNotNone(link.used_at)
        self.assertIn("muvaffaqiyatli ulandi", send_text.call_args.args[1])
