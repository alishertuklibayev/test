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
