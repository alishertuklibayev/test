from pathlib import Path

market_path = Path("core/market.py")
market = market_path.read_text(encoding="utf-8")
market = market.replace(
    "except (HTTPError, URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError):",
    "except Exception:",
)
market = market.replace(
    '    wanted = {}\n    for item in payload:',
    '    if not isinstance(payload, list):\n'
    '        return {"items": [], "date": "", "error": "Markaziy bank javobi noto\'g\'ri formatda."}\n\n'
    '    wanted = {}\n'
    '    for item in payload:',
)
market_path.write_text(market, encoding="utf-8")

tests_path = Path("core/tests.py")
tests = tests_path.read_text(encoding="utf-8")
tests = tests.replace(
    "from django.test import TestCase\n",
    "from django.test import TestCase\nfrom unittest.mock import patch\n",
    1,
)
needle = """    def test_home_page_loads_and_lists_news(self):
"""
new_tests = """    def test_home_page_shows_weather_and_currency_widgets(self):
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

"""
if needle not in tests:
    raise SystemExit("Tests insert nuqtasi topilmadi.")
tests = tests.replace(needle, new_tests + needle, 1)
tests_path.write_text(tests, encoding="utf-8")
print("Market API xatolikdan himoyalandi; 2 ta test qo'shildi.")
