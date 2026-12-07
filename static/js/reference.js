(function () {
  'use strict';

  // 导航折叠
  var toggle = document.querySelector('.ref-nav-toggle');
  var nav = document.querySelector('.ref-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', nav.classList.contains('is-open') ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // 首页轮播
  var slides = Array.prototype.slice.call(document.querySelectorAll('.ref-slide'));
  var dots = Array.prototype.slice.call(document.querySelectorAll('.ref-slide-indicators button'));
  if (!slides.length) return;

  var current = 0;
  var timer = null;

  function show(index) {
    current = (index + slides.length) % slides.length;
    slides.forEach(function (slide, i) {
      slide.classList.toggle('is-active', i === current);
    });
    dots.forEach(function (dot, i) {
      dot.classList.toggle('is-active', i === current);
    });
  }

  function start() {
    stop();
    timer = window.setInterval(function () { show(current + 1); }, 6000);
  }

  function stop() {
    if (timer) { window.clearInterval(timer); timer = null; }
  }

  dots.forEach(function (dot) {
    dot.addEventListener('click', function () {
      show(parseInt(dot.getAttribute('data-slide'), 10));
      start();
    });
  });

  var prev = document.querySelector('.ref-slide-prev');
  var next = document.querySelector('.ref-slide-next');
  if (prev) prev.addEventListener('click', function () { show(current - 1); start(); });
  if (next) next.addEventListener('click', function () { show(current + 1); start(); });

  var hero = document.querySelector('.ref-hero');
  if (hero) {
    hero.addEventListener('mouseenter', stop);
    hero.addEventListener('mouseleave', start);
  }

  start();

  // 站内搜索：按标题/摘要过滤
  var searchInput = document.getElementById('ref-search-input');
  var searchResults = document.getElementById('ref-search-results');
  if (searchInput && searchResults) {
    var items = Array.prototype.slice.call(searchResults.querySelectorAll('[data-search-item]'));
    var filter = function () {
      var q = searchInput.value.trim().toLowerCase();
      items.forEach(function (item) {
        var text = (item.getAttribute('data-search-item') || '').toLowerCase();
        item.style.display = !q || text.indexOf(q) !== -1 ? '' : 'none';
      });
    };
    searchInput.addEventListener('input', filter);
  }
})();
