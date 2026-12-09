from pathlib import Path
import shutil

# Revert only the most recently inserted weather/currency layout elements.
# Keep all prior Django template changes and the existing page design intact.
files_to_backup = [
    Path("templates/index.html"),
    Path("static/css/style.css"),
    Path("static/js/main.js"),
    Path("core/views.py"),
    Path("core/urls.py"),
    Path("core/tests.py"),
    Path("README.md"),
]
backup_dir = Path(".rollback_backup_market_widgets")
backup_dir.mkdir(exist_ok=True)
for file in files_to_backup:
    if file.exists():
        shutil.copy2(file, backup_dir / (file.parent.as_posix().replace("/", "_") + "_" + file.name))


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected exactly one match; found {count}. No safe rollback.")
    return text.replace(old, new, 1)


# 1) Restore the previous topbar (date only; no currency ticker).
index_path = Path("templates/index.html")
html = index_path.read_text(encoding="utf-8")
ticker = """        <div class="rates" aria-label="Valyuta kurslari" data-currency-ticker>
          <span>USD <b data-rate-ticker="USD">—</b></span>
          <span>EUR <b data-rate-ticker="EUR">—</b></span>
          <span>RUB <b data-rate-ticker="RUB">—</b></span>
        </div>
"""
html = replace_once(html, ticker, "", "topbar currency ticker")

# 2) Remove the newly added weather and currency cards from the home page.
weather_start = '        <section class="weather" data-weather-widget>'
weather_end = '      </aside>'
start = html.find(weather_start)
if start < 0:
    raise RuntimeError("Weather widget start not found; no safe rollback.")
end = html.find(weather_end, start)
if end < 0:
    raise RuntimeError("Sidebar closing tag not found; no safe rollback.")
# Include the blank line immediately before the widget, retain </aside>.
while start > 0 and html[start - 1] in " \t":
    start -= 1
if start > 0 and html[start - 1] == "\n":
    start -= 1
html = html[:start] + html[end:]
index_path.write_text(html, encoding="utf-8")
print("Restored templates/index.html to its previous layout.")

# 3) Remove the CSS that was added exclusively for these widgets.
css_path = Path("static/css/style.css")
css = css_path.read_text(encoding="utf-8")
css_marker = "/* ---------- Jonli ob-havo va MB valyuta vidjetlari ---------- */"
if css.count(css_marker) != 1:
    raise RuntimeError("Market widget CSS marker missing or duplicated.")
css = css[:css.index(css_marker)].rstrip() + "\n"
css_path.write_text(css, encoding="utf-8")
print("Removed the additional market-widget CSS.")

# 4) Remove the JavaScript that only initializes the removed widgets.
js_path = Path("static/js/main.js")
js = js_path.read_text(encoding="utf-8")
js_marker = "/* ---------- Ob-havo va valyuta kurslari ---------- */"
if js.count(js_marker) != 1:
    raise RuntimeError("Market widget JS marker missing or duplicated.")
js = js[:js.index(js_marker)].rstrip() + "\n"
js_path.write_text(js, encoding="utf-8")
print("Removed the additional market-widget JavaScript.")

# 5) Remove the now-unused API route and its view export.
urls_path = Path("core/urls.py")
urls = urls_path.read_text(encoding="utf-8")
urls = replace_once(
    urls,
    '    path("api/market-data/", views.market_data, name="market_data"),\n',
    "",
    "market API route",
)
urls_path.write_text(urls, encoding="utf-8")

views_path = Path("core/views.py")
views = views_path.read_text(encoding="utf-8")
views = replace_once(views, "from core.market import market_data\n", "", "market API import")
views = replace_once(
    views,
    ', "market_data"',
    "",
    "market API export",
)
views_path.write_text(views, encoding="utf-8")
print("Removed the unused market API route.")

# 6) Remove only the two tests added for the removed widgets/API.
tests_path = Path("core/tests.py")
tests = tests_path.read_text(encoding="utf-8")
tests = replace_once(
    tests,
    "from unittest.mock import patch\n",
    "",
    "market test mock import",
)
market_test_block = """    def test_home_page_shows_weather_and_currency_widgets(self):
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
tests = replace_once(tests, market_test_block, "", "market-specific tests")
tests_path.write_text(tests, encoding="utf-8")
print("Removed the two tests for the reverted widgets.")

# 7) Remove only the new README paragraph describing these widgets.
readme_path = Path("README.md")
readme = readme_path.read_text(encoding="utf-8")
readme_block = """\n## Ob-havo va valyuta vidjetlari

Bosh sahifadagi ob-havo vidjeti Open-Meteo xizmatidan Toshkent va boshqa tanlanadigan shaharlar uchun joriy ob-havo hamda 4 kunlik prognozni oladi. Valyuta vidjeti O'zbekiston Respublikasi Markaziy bankining ochiq JSON xizmatidan USD, EUR, RUB va GBP kurslarini ko'rsatadi. Yuqori panelda USD, EUR va RUB qisqa kurslari ham chiqadi.

Ma'lumotlar server xotirasida vaqtincha keshlanadi: ob-havo 15 daqiqa, valyuta kurslari 30 daqiqa. Tashqi xizmatlar vaqtincha ishlamasa, vidjet xato yoki mavjud bo'lsa oxirgi keshlangan ma'lumotni ko'rsatadi; qo'lda kiritilgan soxta kurslardan foydalanilmaydi.
"""
if readme.count(readme_block) == 1:
    readme_path.write_text(readme.replace(readme_block, "", 1), encoding="utf-8")

print("Rollback tugadi. Asosiy Django layout saqlandi.")
