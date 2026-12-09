from django.contrib.auth import get_user_model
from django.test import TestCase
from unittest.mock import patch
from django.urls import reverse

from .models import Category, Comment, Contact, New, Subscribe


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

    def test_home_page_shows_weather_and_currency_widgets(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "data-weather-widget")
        self.assertContains(response, "data-currency-rows")
        self.assertContains(response, "data-currency-ticker")

    def test_market_data_endpoint_returns_json(self):
        fake_weather = {"city": "Toshkent", "current": {}, "daily": {}}
        fake_currencies = {"items": [], "date": ""}
        with patch("core.market._weather_for", return_value=fake_weather), patch(
            "core.market._currencies", return_value=fake_currencies
        ):
            response = self.client.get(reverse("market_data"), {"city": "tashkent"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["weather"]["city"], "Toshkent")
        self.assertIn("currencies", response.json())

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

        response = self.client.post(
            self.news.get_absolute_url(),
            {"name": "Ali", "email": "ali@example.com", "text": "Yaxshi maqola."},
        )
        self.assertRedirects(response, self.news.get_absolute_url())
        self.assertEqual(Comment.objects.filter(new=self.news).count(), 1)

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
