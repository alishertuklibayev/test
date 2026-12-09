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
    USD: { symbol: '$', name: 'AQSH dollari' },
    EUR: { symbol: '€', name: 'Yevro' },
    RUB: { symbol: '₽', name: 'Rossiya rubli' },
    GBP: { symbol: '£', name: 'Funt sterling' }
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
    if ([51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82].indexOf(code) !== -1) return ['Yomg‘ir', 'rain.svg'];
    if ([71, 73, 75, 77, 85, 86].indexOf(code) !== -1) return ['Qor', 'rain.svg'];
    if ([95, 96, 99].indexOf(code) !== -1) return ['Momaqaldiroq', 'rain.svg'];
    return ['Ob-havo', 'cloud-sun.svg'];
  }

  function formatDay(isoDate, longName) {
    if (!isoDate) return '';
    var date = new Date(isoDate + 'T12:00:00');
    return new Intl.DateTimeFormat('uz-UZ', {
      weekday: longName ? 'long' : 'short',
      day: 'numeric',
      month: longName ? 'long' : undefined
    }).format(date);
  }

  function showWeatherError(message) {
    if (!weatherBox) return;
    var desc = weatherBox.querySelector('[data-weather-desc]');
    var days = weatherBox.querySelector('[data-weather-days]');
    if (desc) desc.textContent = message || 'Ob-havo ma’lumoti vaqtincha mavjud emas.';
    if (days) days.innerHTML = '<li>Prognoz yuklanmadi</li>';
  }

  function renderWeather(data) {
    if (!weatherBox || !data) return;
    if (data.city) weatherBox.querySelector('[data-weather-city]').textContent = data.city;
    if (data.error || !data.current) {
      showWeatherError(data.error);
      return;
    }

    var current = data.current;
    var daily = data.daily || {};
    var info = weatherInfo(current.weather_code);
    weatherBox.querySelector('[data-weather-temp]').textContent =
      Math.round(Number(current.temperature_2m)) + '°';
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
    weatherBox.querySelector('[data-weather-details]').textContent = details.join(' · ');

    var days = weatherBox.querySelector('[data-weather-days]');
    days.replaceChildren();
    (daily.time || []).slice(0, 4).forEach(function (day, index) {
      var dayInfo = weatherInfo((daily.weather_code || [])[index]);
      var li = document.createElement('li');
      var icon = document.createElement('img');
      icon.src = '/static/img/weather/' + dayInfo[1];
      icon.alt = dayInfo[0];
      var label = document.createElement('span');
      label.textContent = index === 0 ? 'Bugun' : formatDay(day, false);
      var high = Number((daily.temperature_2m_max || [])[index]);
      var low = Number((daily.temperature_2m_min || [])[index]);
      var temp = document.createElement('b');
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
      var empty = document.createElement('tr');
      var cell = document.createElement('td');
      cell.colSpan = 3;
      cell.className = 'market-loading';
      cell.textContent = data.error || 'Kurslarni yuklab bo‘lmadi.';
      empty.appendChild(cell);
      currencyRows.appendChild(empty);
      return;
    }

    items.forEach(function (item) {
      var meta = currencyNames[item.code] || { symbol: '', name: item.code };
      var row = document.createElement('tr');
      var currency = document.createElement('td');
      var currencyLabel = document.createElement('span');
      currencyLabel.className = 'cur';
      var flag = document.createElement('span');
      flag.className = 'flag';
      flag.textContent = meta.symbol;
      var code = document.createElement('span');
      code.textContent = item.code;
      currencyLabel.append(flag, code);
      currency.appendChild(currencyLabel);

      var rate = document.createElement('td');
      rate.textContent = number(item.rate);
      var diff = document.createElement('td');
      var change = Number(item.diff);
      diff.className = change > 0 ? 'up' : (change < 0 ? 'down' : '');
      diff.textContent = (change > 0 ? '+' : '') + number(change);

      row.append(currency, rate, diff);
      currencyRows.appendChild(row);
    });
  }

  function loadMarketData() {
    var city = citySelect ? citySelect.value : 'tashkent';
    var url = '/api/market-data/?city=' + encodeURIComponent(city);
    fetch(url, { headers: { 'Accept': 'application/json' }, cache: 'no-store' })
      .then(function (response) {
        if (!response.ok) throw new Error('Server javobi: ' + response.status);
        return response.json();
      })
      .then(function (data) {
        renderWeather(data.weather);
        renderCurrencies(data.currencies);
      })
      .catch(function () {
        showWeatherError('Ob-havo ma’lumoti vaqtincha mavjud emas.');
        if (currencyRows) {
          currencyRows.innerHTML = '<tr><td colspan="3" class="market-loading">Valyuta kurslarini yuklab bo‘lmadi.</td></tr>';
        }
        if (currencyDate) currencyDate.textContent = 'Ma’lumot vaqtincha mavjud emas';
        Object.keys(currencyNames).forEach(function (code) {
          var ticker = document.querySelector('[data-rate-ticker="' + code + '"]');
          if (ticker) ticker.textContent = '—';
        });
      });
  }

  if (weatherBox || currencyRows) {
    if (citySelect) citySelect.addEventListener('change', loadMarketData);
    loadMarketData();
  }
})();
