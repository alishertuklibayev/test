from pathlib import Path

source = Path("original_backup_index.html").read_text(encoding="utf-8")
template = source

def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected one match, found {count}")
    return text.replace(old, new, 1)

# Restore original header/topbar appearance, but use live values.
template = replace_once(
    template,
    '<span class="topbar__date">Shanba, 31 oktabr 2026</span>',
    '<span class="topbar__date">{% now "j F Y" %}</span>',
    "topbar date",
)

rates_start = template.find('        <ul class="rates">')
rates_end = template.find('        </ul>', rates_start)
if rates_start < 0 or rates_end < 0:
    raise RuntimeError("Original topbar rates not found")
rates_end += len('        </ul>')
rates_html = """        <div class="rates" aria-label="Valyuta kurslari" data-currency-ticker>
          <span>USD <b data-rate-ticker="USD">—</b></span>
          <span>EUR <b data-rate-ticker="EUR">—</b></span>
          <span>RUB <b data-rate-ticker="RUB">—</b></span>
        </div>"""
template = template[:rates_start] + rates_html + template[rates_end:]

# Dynamic navigation, search and news ticker.
nav_start = template.find('        <ul class="nav__list">')
nav_end = template.find('        </ul>', nav_start)
if nav_start < 0 or nav_end < 0:
    raise RuntimeError("Navigation list not found")
nav_end += len('        </ul>')
nav_html = """        <ul class="nav__list">
          {% for nav_category in categories %}
            <li><a href="{{ nav_category.get_absolute_url }}" class="nav__link">{{ nav_category.name }}</a></li>
          {% empty %}
            <li><a href="{% url 'category' %}" class="nav__link">Yangiliklar</a></li>
          {% endfor %}
        </ul>"""
template = template[:nav_start] + nav_html + template[nav_end:]

template = template.replace('action="search.html"', 'action="{% url \'search\' %}"')
template = template.replace('href="search.html"', 'href="{% url \'search\' %}"')
template = template.replace('href="index.html"', 'href="{% url \'home\' %}"')
template = template.replace('href="category.html"', 'href="{% url \'category\' %}"')
template = template.replace('href="contact.html"', 'href="{% url \'contact\' %}"')

ticker_start = template.find('        <ul class="ticker__list">')
ticker_end = template.find('        </ul>', ticker_start)
if ticker_start < 0 or ticker_end < 0:
    raise RuntimeError("Ticker list not found")
ticker_end += len('        </ul>')
ticker_html = """        <ul class="ticker__list">
          {% for ticker_news in breaking_news %}
            <li><a href="{{ ticker_news.get_absolute_url }}"><time>{{ ticker_news.created|date:"H:i" }}</time>{{ ticker_news.title }}</a></li>
          {% empty %}
            <li><span><time>--:--</time>Hozircha tezkor yangiliklar yo'q.</span></li>
          {% endfor %}
          {% for ticker_news in breaking_news %}
            <li aria-hidden="true"><a href="{{ ticker_news.get_absolute_url }}"><time>{{ ticker_news.created|date:"H:i" }}</time>{{ ticker_news.title }}</a></li>
          {% endfor %}
        </ul>"""
template = template[:ticker_start] + ticker_html + template[ticker_end:]

main_start_marker = '  <!-- ===================== ASOSIY QISM ===================== -->'
footer_marker = '  <!-- ===================== FOOTER ===================== -->'
main_start = template.find(main_start_marker)
main_end = template.find(footer_marker, main_start)
if main_start < 0 or main_end < 0:
    raise RuntimeError("Main/footer markers not found")

main_html = r"""
  <!-- ===================== ASOSIY QISM ===================== -->
  <main class="main">
    <div class="container">
      <section class="hero" aria-label="Asosiy yangiliklar">
        {% if featured_news %}
          <article class="card card--overlay card--xl">
            <div class="card__media">
              {% if featured_news.image %}<img src="{{ featured_news.image.url }}" alt="{{ featured_news.title }}">
              {% else %}<img src="{% static 'img/news/bazaar.svg' %}" alt="">{% endif %}
            </div>
            <div class="card__body">
              <a class="tag tag--solid" href="{{ featured_news.category.get_absolute_url }}">{{ featured_news.category.name }}</a>
              <h1 class="card__title"><a href="{{ featured_news.get_absolute_url }}">{{ featured_news.title }}</a></h1>
              <p class="card__excerpt">{{ featured_news.short_desc|truncatewords:30 }}</p>
              <div class="meta">
                <time class="meta__date">{{ featured_news.created|date:"d.m.Y H:i" }}</time>
                <span class="meta__views">{{ featured_news.view }}</span>
                <span class="meta__comments">{{ featured_news.comments.count }}</span>
              </div>
            </div>
          </article>
        {% else %}
          <article class="card card--overlay card--xl">
            <div class="card__body"><h1 class="card__title">1news.uz</h1><p class="card__excerpt">Hozircha yangiliklar joylanmagan.</p></div>
          </article>
        {% endif %}

        {% for item in latest_news|slice:"1:3" %}
          <article class="card card--overlay">
            <div class="card__media">
              {% if item.image %}<img src="{{ item.image.url }}" alt="{{ item.title }}" loading="lazy">
              {% else %}<img src="{% static 'img/news/tech.svg' %}" alt="" loading="lazy">{% endif %}
            </div>
            <div class="card__body">
              <a class="tag tag--solid" href="{{ item.category.get_absolute_url }}">{{ item.category.name }}</a>
              <h2 class="card__title"><a href="{{ item.get_absolute_url }}">{{ item.title }}</a></h2>
              <div class="meta"><time class="meta__date">{{ item.created|date:"d.m.Y" }}</time><span class="meta__views">{{ item.view }}</span></div>
            </div>
          </article>
        {% endfor %}

        <aside class="feed-box">
          <div class="feed-box__head">So'nggi yangiliklar <span class="live">Jonli</span></div>
          <ul class="feed">
            {% for item in latest_feed %}
              <li class="feed__item">
                <time>{{ item.created|date:"H:i" }}</time>
                <div>
                  <a href="{{ item.get_absolute_url }}">{{ item.title }}</a>
                  <div><a class="tag" href="{{ item.category.get_absolute_url }}">{{ item.category.name }}</a></div>
                </div>
              </li>
            {% empty %}
              <li class="feed__item">Hozircha yangiliklar yo'q.</li>
            {% endfor %}
          </ul>
          <a href="{% url 'category' %}" class="feed-box__more">Barcha yangiliklar</a>
        </aside>
      </section>

      <section class="section">
        <div class="section-head">
          <h2 class="section-title">Ommabop</h2>
          <a href="{% url 'category' %}" class="section-link">Barchasi <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
        <div class="grid grid--4 grid--scroll">
          {% for item in popular_news %}
            <article class="card">
              <div class="card__media">
                {% if item.image %}<img src="{{ item.image.url }}" alt="{{ item.title }}" loading="lazy">
                {% else %}<img src="{% static 'img/news/tech.svg' %}" alt="" loading="lazy">{% endif %}
                <a class="tag tag--solid" href="{{ item.category.get_absolute_url }}">{{ item.category.name }}</a>
              </div>
              <div class="card__body">
                <h3 class="card__title"><a href="{{ item.get_absolute_url }}">{{ item.title }}</a></h3>
                <div class="meta"><time class="meta__date">{{ item.created|date:"d.m.Y" }}</time><span class="meta__views">{{ item.view }}</span></div>
              </div>
            </article>
          {% empty %}<p>Hozircha ommabop yangiliklar yo'q.</p>{% endfor %}
        </div>
      </section>

      <a href="https://neocoder.netlify.app" class="ad ad--wide" target="_blank" rel="noopener sponsored">
        <picture>
          <source media="(max-width: 768px)" srcset="{% static 'img/ads/neocoder-side.svg' %}">
          <img src="{% static 'img/ads/neocoder-wide.svg' %}" alt="NeoCoder" loading="lazy">
        </picture>
      </a>

      <div class="layout">
        <div class="main-column">
          {% for section in sections %}
            {% if section.news %}
              <section class="section">
                <div class="section-head">
                  <h2 class="section-title">{{ section.category.name }}</h2>
                  <a href="{{ section.category.get_absolute_url }}" class="section-link">Barchasi <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
                </div>
                <div class="grid grid--2">
                  {% for item in section.news %}
                    <article class="card">
                      <div class="card__media">
                        {% if item.image %}<img src="{{ item.image.url }}" alt="{{ item.title }}" loading="lazy">
                        {% else %}<img src="{% static 'img/news/society.svg' %}" alt="" loading="lazy">{% endif %}
                        <a class="tag tag--solid" href="{{ section.category.get_absolute_url }}">{{ section.category.name }}</a>
                      </div>
                      <div class="card__body">
                        <h3 class="card__title"><a href="{{ item.get_absolute_url }}">{{ item.title }}</a></h3>
                        <p class="card__excerpt">{{ item.short_desc|truncatewords:22 }}</p>
                        <div class="meta"><time class="meta__date">{{ item.created|date:"d.m.Y" }}</time><span class="meta__views">{{ item.view }}</span></div>
                      </div>
                    </article>
                  {% endfor %}
                </div>
              </section>
            {% endif %}
          {% empty %}
            <section class="section"><p>Bo'limlarda hozircha yangiliklar yo'q.</p></section>
          {% endfor %}
        </div>

        <aside class="sidebar">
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
            <ul class="weather__days" data-weather-days><li>Yuklanmoqda...</li></ul>
          </section>

          <section class="widget">
            <h3 class="widget__title">Valyuta kurslari <span class="meta" data-currency-date>MB rasmiy kursi</span></h3>
            <table class="rates-table">
              <thead><tr><th>Valyuta</th><th>Kurs</th><th>O'zgarish</th></tr></thead>
              <tbody data-currency-rows><tr><td colspan="3">Kurslar yuklanmoqda...</td></tr></tbody>
            </table>
          </section>

          <section class="widget">
            <h3 class="widget__title">So'nggi xabarlar</h3>
            <div class="stack">
              {% for item in global_latest_news|slice:"0:4" %}
                <article class="card card--row">
                  <div class="card__media">
                    {% if item.image %}<img src="{{ item.image.url }}" alt="{{ item.title }}" loading="lazy">
                    {% else %}<img src="{% static 'img/news/tech.svg' %}" alt="" loading="lazy">{% endif %}
                  </div>
                  <div class="card__body">
                    <span class="tag">{{ item.category.name }}</span>
                    <h3 class="card__title"><a href="{{ item.get_absolute_url }}">{{ item.title }}</a></h3>
                  </div>
                </article>
              {% empty %}<p>Hozircha xabarlar yo'q.</p>{% endfor %}
            </div>
          </section>

          <section class="widget slider" data-slider>
            <h3 class="widget__title">
              Fotogalereya
              <span class="slider__nav">
                <button type="button" class="slider__btn" data-prev aria-label="Oldingi"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
                <button type="button" class="slider__btn" data-next aria-label="Keyingi"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
              </span>
            </h3>
            <div class="slider__track">
              <figure class="photo-slide"><img src="{% static 'img/news/culture-ikat.svg' %}" alt="" loading="lazy"><figcaption>Milliy hunarmandchilik</figcaption></figure>
              <figure class="photo-slide"><img src="{% static 'img/news/mountains.svg' %}" alt="" loading="lazy"><figcaption>O'zbekiston tabiati</figcaption></figure>
              <figure class="photo-slide"><img src="{% static 'img/news/bazaar.svg' %}" alt="" loading="lazy"><figcaption>Shahar hayoti</figcaption></figure>
            </div>
          </section>

          <section class="subscribe">
            <h3 class="subscribe__title">Kunning asosiy yangiliklari pochtangizda</h3>
            <p>Eng muhim xabarlarni email orqali oling.</p>
            <form action="{% url 'subscribe' %}" method="post">{% csrf_token %}
              <input type="email" name="email" class="input" placeholder="Email manzilingiz" required>
              <button type="submit" class="btn btn--block">Obuna bo'lish</button>
            </form>
          </section>
        </aside>
      </div>
    </div>
  </main>

"""
template = template[:main_start] + main_html + template[main_end:]

# Make the original footer point to Django routes and database categories.
footer_start = template.find('  <!-- ===================== FOOTER ===================== -->')
if footer_start < 0:
    raise RuntimeError("Footer marker not found")
footer = template[footer_start:]
footer = footer.replace("© 2017–2026 1news.uz", "© 2017–{% now 'Y' %} 1news.uz")

category_list_start = footer.find('          <ul class="footer__links">')
category_list_end = footer.find('          </ul>', category_list_start)
if category_list_start < 0 or category_list_end < 0:
    raise RuntimeError("Footer category links not found")
category_list_end += len('          </ul>')
footer = footer[:category_list_start] + """          <ul class="footer__links">
            {% for footer_category in footer_categories %}
              <li><a href="{{ footer_category.get_absolute_url }}">{{ footer_category.name }}</a></li>
            {% empty %}
              <li><a href="{% url 'category' %}">Yangiliklar</a></li>
            {% endfor %}
          </ul>""" + footer[category_list_end:]
template = template[:footer_start] + footer

Path("templates/index.html").write_text(template, encoding="utf-8")
print("Original 1news.uz home design restored with dynamic Django news and live market placeholders.")
print("Template lines:", len(template.splitlines()))
