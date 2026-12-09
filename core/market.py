"""Ob-havo va valyuta kurslari uchun tashqi manbalar integratsiyasi."""
import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.core.cache import cache
from django.http import JsonResponse
from django.views.decorators.http import require_GET


CITIES = {
    "tashkent": {"name": "Toshkent", "lat": 41.2995, "lon": 69.2401},
    "samarkand": {"name": "Samarqand", "lat": 39.6542, "lon": 66.9597},
    "bukhara": {"name": "Buxoro", "lat": 39.7747, "lon": 64.4286},
    "namangan": {"name": "Namangan", "lat": 41.0011, "lon": 71.6726},
    "andijan": {"name": "Andijon", "lat": 40.7821, "lon": 72.3442},
    "fergana": {"name": "Farg'ona", "lat": 40.3864, "lon": 71.7864},
    "nukus": {"name": "Nukus", "lat": 42.4600, "lon": 59.6103},
    "urgench": {"name": "Urganch", "lat": 41.5500, "lon": 60.6333},
}
CURRENCY_CODES = ("USD", "EUR", "RUB", "GBP")


def _get_json(url):
    request = Request(
        url,
        headers={
            "User-Agent": "1news.uz/1.0 (news website)",
            "Accept": "application/json",
        },
    )
    with urlopen(request, timeout=6) as response:
        return json.loads(response.read().decode("utf-8"))


def _get_cached_json(key, url, fresh_seconds, stale_seconds):
    cached = cache.get(key)
    if cached is not None:
        return cached, False

    try:
        result = _get_json(url)
        cache.set(key, result, fresh_seconds)
        cache.set(f"{key}:stale", result, stale_seconds)
        return result, False
    except Exception:
        stale = cache.get(f"{key}:stale")
        if stale is not None:
            return stale, True
        return None, False


def _weather_for(city_key):
    city = CITIES[city_key]
    params = urlencode({
        "latitude": city["lat"],
        "longitude": city["lon"],
        "current": (
            "temperature_2m,relative_humidity_2m,apparent_temperature,"
            "precipitation,weather_code,wind_speed_10m"
        ),
        "daily": "weather_code,temperature_2m_max,temperature_2m_min",
        "timezone": "Asia/Tashkent",
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "forecast_days": 4,
    })
    payload, stale = _get_cached_json(
        f"1news:weather:{city_key}",
        f"https://api.open-meteo.com/v1/forecast?{params}",
        fresh_seconds=900,
        stale_seconds=21600,
    )
    if not payload:
        return {"city": city["name"], "error": "Ob-havo ma'lumotini hozircha olib bo'lmadi."}

    return {
        "city": city["name"],
        "current": payload.get("current", {}),
        "daily": payload.get("daily", {}),
        "stale": stale,
    }


def _currencies():
    payload, stale = _get_cached_json(
        "1news:currency-rates",
        "https://cbu.uz/uz/arkhiv-kursov-valyut/json/",
        fresh_seconds=1800,
        stale_seconds=259200,
    )
    if not payload:
        return {"items": [], "date": "", "error": "Markaziy bank kurslarini hozircha olib bo'lmadi."}

    if not isinstance(payload, list):
        return {"items": [], "date": "", "error": "Markaziy bank javobi noto'g'ri formatda."}

    wanted = {}
    for item in payload:
        if not isinstance(item, dict):
            continue
        code = item.get("Ccy")
        if code not in CURRENCY_CODES:
            continue
        try:
            rate = float(str(item.get("Rate", "0")).replace(",", "."))
            diff = float(str(item.get("Diff", "0")).replace(",", "."))
        except (TypeError, ValueError):
            continue
        wanted[code] = {
            "code": code,
            "rate": rate,
            "diff": diff,
            "date": item.get("Date", ""),
        }

    return {
        "items": [wanted[code] for code in CURRENCY_CODES if code in wanted],
        "date": next(iter(wanted.values()))["date"] if wanted else "",
        "stale": stale,
        "error": "" if wanted else "Kurslar ro'yxatida kerakli valyutalar topilmadi.",
    }


@require_GET
def market_data(request):
    """Tanlangan shahar ob-havosini alohida endpoint orqali beradi."""
    city_key = request.GET.get("city", "tashkent").lower()
    if city_key not in CITIES:
        city_key = "tashkent"
    return JsonResponse({"weather": _weather_for(city_key)})


@require_GET
def currency_rates(request):
    """Markaziy bankning rasmiy valyuta kurslarini beradi."""
    return JsonResponse(_currencies())
