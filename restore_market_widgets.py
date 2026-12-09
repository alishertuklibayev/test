from pathlib import Path

target = Path("templates/index.html")
html = target.read_text(encoding="utf-8")

old_date = '<span class="topbar__date">{% now "j F Y" %}</span>'
new_date = """<span class="topbar__date">{% now "j F Y" %}</span>
        <div class="rates" aria-label="Valyuta kurslari" data-currency-ticker>
          <span>USD <b data-rate-ticker="USD">—</b></span>
          <span>EUR <b data-rate-ticker="EUR">—</b></span>
          <span>RUB <b data-rate-ticker="RUB">—</b></span>
        </div>"""
if old_date not in html:
    raise SystemExit("Topbar sana joyi topilmadi; o'zgartirish bekor qilindi.")
html = html.replace(old_date, new_date, 1)

old_aside = """        <a href="{% url 'category' %}" class="feed-box__more">Barcha yangiliklar</a>
      </aside>"""
new_aside = """        <a href="{% url 'category' %}" class="feed-box__more">Barcha yangiliklar</a>

        <section class="weather" data-weather-widget>
          <div class="weather__top">
            <div>
              <div class="weather__city" data-weather-city>Toshkent</div>
              <div class="weather__date" data-weather-date>Ob-havo ma'lumoti</div>
            </div>
            <select class="select" aria-label="Shaharni tanlang" data-weather-city-select>
              <option value="tashkent">Toshkent</option>
              <option value="samarkand">Samarqand</option>
              <option value="bukhara">Buxoro</option>
              <option value="namangan">Namangan</option>
              <option value="andijan">Andijon</option>
              <option value="fergana">Farg'ona</option>
              <option value="nukus">Nukus</option>
              <option value="urgench">Urganch</option>
            </select>
          </div>
          <div class="weather__now">
            <img src="{% static 'img/weather/cloud-sun.svg' %}" alt="" data-weather-icon>
            <div>
              <div class="weather__temp" data-weather-temp>—°</div>
              <div class="weather__desc" data-weather-desc>Ob-havo yuklanmoqda...</div>
              <div class="weather__details" data-weather-details></div>
            </div>
          </div>
          <ul class="weather__days" data-weather-days>
            <li>Yuklanmoqda...</li>
          </ul>
          <div class="market-source">Manba: Open-Meteo</div>
        </section>

        <section class="widget currency-widget">
          <h3 class="widget__title">Valyuta kurslari <span class="market-date" data-currency-date>MB rasmiy kursi</span></h3>
          <table class="rates-table">
            <thead>
              <tr><th>Valyuta</th><th>Kurs (so'm)</th><th>O'zgarish</th></tr>
            </thead>
            <tbody data-currency-rows>
              <tr><td colspan="3" class="market-loading">Kurslar yuklanmoqda...</td></tr>
            </tbody>
          </table>
          <div class="market-source">Manba: O'zbekiston Respublikasi Markaziy banki</div>
        </section>
      </aside>"""
if old_aside not in html:
    raise SystemExit("Bosh sahifa yon paneli topilmadi; o'zgartirish bekor qilindi.")
html = html.replace(old_aside, new_aside, 1)

target.write_text(html, encoding="utf-8")
print("Ob-havo va valyuta vidjetlari index.html ga qo'shildi.")
