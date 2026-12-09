/* =========================================================
   1NEWS.UZ — interfeys skriptlari (kutubxonasiz, toza JS)
   Bu fayl faqat sahifa xatti-harakatlari uchun:
   menyu, qidiruv, tungi rejim, slayder, "yuqoriga" tugmasi.
   Yangiliklar ma'lumotlari HTML ichida turadi.
   ========================================================= */
(function () {
  'use strict';

  var root = document.documentElement;

  /* ---------- Tungi / kunduzgi rejim ---------- */
  var themeBtn = document.querySelector('[data-theme-toggle]');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  }

  /* ---------- Mobil menyu ---------- */
  var nav = document.querySelector('.nav');
  var overlay = document.querySelector('.overlay');

  function toggleMenu(open) {
    if (!nav) return;
    nav.classList.toggle('is-open', open);
    if (overlay) overlay.classList.toggle('is-open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  }

  document.querySelectorAll('[data-menu-open]').forEach(function (btn) {
    btn.addEventListener('click', function () { toggleMenu(true); });
  });
  document.querySelectorAll('[data-menu-close]').forEach(function (btn) {
    btn.addEventListener('click', function () { toggleMenu(false); });
  });

  /* ---------- Qidiruv paneli ---------- */
  var searchBtn = document.querySelector('[data-search-toggle]');
  var searchPanel = document.querySelector('.search-panel');
  if (searchBtn && searchPanel) {
    searchBtn.addEventListener('click', function () {
      var open = searchPanel.classList.toggle('is-open');
      searchBtn.setAttribute('aria-expanded', open);
      if (open) searchPanel.querySelector('input').focus();
    });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    toggleMenu(false);
    if (searchPanel) searchPanel.classList.remove('is-open');
  });

  /* ---------- Scroll: header soyasi va "yuqoriga" tugmasi ---------- */
  var header = document.querySelector('.header');
  var toTop = document.querySelector('.to-top');

  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('is-scrolled', y > 10);
    if (toTop) toTop.classList.toggle('is-visible', y > 600);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  if (toTop) {
    toTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* ---------- Slayderlar ---------- */
  document.querySelectorAll('[data-slider]').forEach(function (slider) {
    var track = slider.querySelector('.slider__track');
    var prev = slider.querySelector('[data-prev]');
    var next = slider.querySelector('[data-next]');
    if (!track) return;

    function go(dir) {
      var max = track.scrollWidth - track.clientWidth;
      var target = track.scrollLeft + dir * track.clientWidth;
      if (target > max + 5) target = 0;          // oxiridan boshiga
      if (target < -5) target = max;             // boshidan oxiriga
      track.scrollTo({ left: target, behavior: 'smooth' });
    }

    if (prev) prev.addEventListener('click', function () { go(-1); });
    if (next) next.addEventListener('click', function () { go(1); });

    // Avtomatik aylantirish (data-autoplay="5000")
    var delay = parseInt(slider.getAttribute('data-autoplay'), 10);
    if (delay) {
      var timer = setInterval(function () { go(1); }, delay);
      slider.addEventListener('mouseenter', function () { clearInterval(timer); });
    }
  });
})();

/* ---------- Ob-havo va valyuta kurslari ---------- */
(function () {
  'use strict';

  var weatherBox = document.querySelector('[data-weather-widget]');
  var citySelect = document.querySelector('[data-weather-city-select]');
  var currencyRows = document.querySelector('[data-currency-rows]');
  var currencyDate = document.querySelector('[data-currency-date]');
  var currencyNames = {
    USD: { symbol: '$' }, EUR: { symbol: '€' },
    RUB: { symbol: '₽' }, GBP: { symbol: '£' }
  };

  function number(value, digits) {
    var numeric = Number(value);
    if (!Number.isFinite(numeric)) return '—';
    return new Intl.NumberFormat('uz-UZ', {
      minimumFractionDigits: digits === undefined ? 2 : digits,
      maximumFractionDigits: digits === undefined ? 2 : digits
    }).format(numeric);
  }

  function weatherInfo(code) {
    code = Number(code);
    if (code === 0) return ['Ochiq, quyoshli', 'sun.svg'];
    if (code === 1 || code === 2) return ['Qisman bulutli', 'cloud-sun.svg'];
    if (code === 3 || code === 45 || code === 48) return ['Bulutli', 'cloud.svg'];
    if ([51,53,55,56,57,61,63,65,66,67,80,81,82].indexOf(code) !== -1) return ['Yomg‘ir', 'rain.svg'];
    if ([71,73,75,77,85,86].indexOf(code) !== -1) return ['Qor', 'rain.svg'];
    if ([95,96,99].indexOf(code) !== -1) return ['Momaqaldiroq', 'rain.svg'];
    return ['Ob-havo', 'cloud-sun.svg'];
  }

  function formatDay(value, longName) {
    if (!value) return '';
    return new Intl.DateTimeFormat('uz-UZ', {
      weekday: longName ? 'long' : 'short',
      day: 'numeric',
      month: longName ? 'long' : undefined
    }).format(new Date(value + 'T12:00:00'));
  }

  function renderWeather(data) {
    if (!weatherBox || !data) return;
    if (data.city) weatherBox.querySelector('[data-weather-city]').textContent = data.city;
    if (data.error || !data.current) {
      weatherBox.querySelector('[data-weather-desc]').textContent =
        data.error || 'Ob-havo ma’lumoti vaqtincha mavjud emas.';
      weatherBox.querySelector('[data-weather-days]').innerHTML = '<li>Prognoz yuklanmadi</li>';
      return;
    }

    var current = data.current;
    var daily = data.daily || {};
    var info = weatherInfo(current.weather_code);
    var currentTemp = Number(current.temperature_2m);
    weatherBox.querySelector('[data-weather-temp]').textContent =
      Number.isFinite(currentTemp) ? Math.round(currentTemp) + '°' : '—°';
    weatherBox.querySelector('[data-weather-desc]').textContent = info[0];
    weatherBox.querySelector('[data-weather-icon]').src = '/static/img/weather/' + info[1];

    var dateValue = (current.time || '').slice(0, 10) || ((daily.time || [])[0] || '');
    weatherBox.querySelector('[data-weather-date]').textContent =
      (dateValue ? formatDay(dateValue, true) : 'Bugungi ob-havo') +
      (data.stale ? ' · so‘nggi saqlangan ma’lumot' : '');

    var details = [];
    if (current.apparent_temperature !== undefined) details.push('His etilishi ' + Math.round(current.apparent_temperature) + '°');
    if (current.relative_humidity_2m !== undefined) details.push('Namlik ' + Math.round(current.relative_humidity_2m) + '%');
    if (current.wind_speed_10m !== undefined) details.push('Shamol ' + number(current.wind_speed_10m, 0) + ' km/soat');
    var detailsNode = weatherBox.querySelector('[data-weather-details]');
    if (detailsNode) detailsNode.textContent = details.join(' · ');

    var days = weatherBox.querySelector('[data-weather-days]');
    days.replaceChildren();
    (daily.time || []).slice(0, 4).forEach(function (day, index) {
      var forecast = weatherInfo((daily.weather_code || [])[index]);
      var li = document.createElement('li');
      var label = document.createElement('span');
      var icon = document.createElement('img');
      var temp = document.createElement('b');
      label.textContent = index === 0 ? 'Bugun' : formatDay(day, false);
      icon.src = '/static/img/weather/' + forecast[1];
      icon.alt = forecast[0];
      var high = Number((daily.temperature_2m_max || [])[index]);
      var low = Number((daily.temperature_2m_min || [])[index]);
      temp.textContent = (Number.isFinite(high) ? Math.round(high) + '°' : '—') +
        ' / ' + (Number.isFinite(low) ? Math.round(low) + '°' : '—');
      li.append(label, icon, temp);
      days.appendChild(li);
    });
  }

  function renderCurrencies(data) {
    if (!data) return;
    var items = data.items || [];
    if (currencyDate) {
      currencyDate.textContent = data.date
        ? 'MB · ' + data.date + (data.stale ? ' · keshlangan' : '')
        : 'MB rasmiy kursi';
    }

    Object.keys(currencyNames).forEach(function (code) {
      var ticker = document.querySelector('[data-rate-ticker="' + code + '"]');
      var found = items.find(function (item) { return item.code === code; });
      if (ticker) ticker.textContent = found ? number(found.rate) : '—';
    });

    if (!currencyRows) return;
    currencyRows.replaceChildren();
    if (!items.length) {
      var emptyRow = document.createElement('tr');
      var emptyCell = document.createElement('td');
      emptyCell.colSpan = 3;
      emptyCell.textContent = data.error || 'Kurslarni yuklab bo‘lmadi.';
      emptyRow.appendChild(emptyCell);
      currencyRows.appendChild(emptyRow);
      return;
    }

    items.forEach(function (item) {
      var meta = currencyNames[item.code] || { symbol: '' };
      var row = document.createElement('tr');
      var labelCell = document.createElement('td');
      var label = document.createElement('span');
      label.className = 'cur';
      var symbol = document.createElement('span');
      symbol.className = 'flag';
      symbol.textContent = meta.symbol;
      var code = document.createElement('span');
      code.textContent = item.code;
      label.append(symbol, code);
      labelCell.appendChild(label);

      var valueCell = document.createElement('td');
      valueCell.textContent = number(item.rate);
      var changeCell = document.createElement('td');
      var change = Number(item.diff);
      changeCell.className = change > 0 ? 'up' : (change < 0 ? 'down' : '');
      changeCell.textContent = (change > 0 ? '+' : '') + number(change);
      row.append(labelCell, valueCell, changeCell);
      currencyRows.appendChild(row);
    });
  }

  function loadWeather() {
    if (!weatherBox) return;
    var city = citySelect ? citySelect.value : 'tashkent';
    fetch('/api/market-data/?city=' + encodeURIComponent(city), {
      headers: { 'Accept': 'application/json' },
      cache: 'no-store'
    })
      .then(function (response) {
        if (!response.ok) throw new Error('Server javobi: ' + response.status);
        return response.json();
      })
      .then(function (data) { renderWeather(data.weather); })
      .catch(function () {
        weatherBox.querySelector('[data-weather-desc]').textContent =
          'Ob-havo ma’lumoti vaqtincha mavjud emas.';
        weatherBox.querySelector('[data-weather-days]').innerHTML = '<li>Prognoz yuklanmadi</li>';
      });
  }

  function loadCurrencies() {
    if (!currencyRows && !document.querySelector('[data-currency-ticker]')) return;
    fetch('/api/currency-rates/', {
      headers: { 'Accept': 'application/json' },
      cache: 'no-store'
    })
      .then(function (response) {
        if (!response.ok) throw new Error('Server javobi: ' + response.status);
        return response.json();
      })
      .then(renderCurrencies)
      .catch(function () {
        if (currencyRows) currencyRows.innerHTML =
          '<tr><td colspan="3">Valyuta kurslarini yuklab bo‘lmadi. Keyinroq qayta urinib ko‘ring.</td></tr>';
        Object.keys(currencyNames).forEach(function (code) {
          var ticker = document.querySelector('[data-rate-ticker="' + code + '"]');
          if (ticker) ticker.textContent = '—';
        });
      });
  }

  if (citySelect) citySelect.addEventListener('change', loadWeather);
  if (weatherBox) {
    loadWeather();
    window.setInterval(loadWeather, 15 * 60 * 1000);
  }
  if (currencyRows || document.querySelector('[data-currency-ticker]')) {
    loadCurrencies();
    window.setInterval(loadCurrencies, 30 * 60 * 1000);
  }
})();
