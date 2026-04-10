(function () {
  'use strict';

  var body = document.body;
  var toggle = document.querySelector('.nav-toggle');
  var shell = document.querySelector('.nav-shell');
  var backdrop = document.getElementById('nav-backdrop');

  function setNavOpen(open) {
    if (!toggle || !shell) return;
    body.classList.toggle('nav-open', open);
    shell.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (backdrop) backdrop.hidden = !open;
  }

  if (toggle && shell) {
    toggle.addEventListener('click', function () {
      setNavOpen(!body.classList.contains('nav-open'));
    });
    shell.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        setNavOpen(false);
      });
    });
  }

  if (backdrop) {
    backdrop.addEventListener('click', function () {
      setNavOpen(false);
    });
  }

  document.querySelectorAll('.filter-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var filter = btn.getAttribute('data-filter');
      document.querySelectorAll('.filter-btn').forEach(function (b) {
        b.classList.toggle('is-active', b === btn);
      });
      document.querySelectorAll('.project-card').forEach(function (card) {
        var st = card.getAttribute('data-status');
        var show = filter === 'all' || st === filter;
        card.classList.toggle('is-hidden', !show);
      });
    });
  });

  function parseNum(id) {
    var el = document.getElementById(id);
    if (!el) return NaN;
    var v = parseFloat(String(el.value).replace(',', '.'));
    return v;
  }

  function formatMoney(n) {
    if (!isFinite(n) || n < 0) return '—';
    return (
      Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' ₽'
    );
  }

  function runCalc() {
    var price = parseNum('calc-price');
    var downPct = parseNum('calc-down');
    var years = parseNum('calc-years');
    var annual = parseNum('calc-rate');
    var out = document.getElementById('calc-payment');
    if (!out) return;

    if (!isFinite(price) || price <= 0 || !isFinite(downPct) || downPct < 0) {
      out.textContent = '—';
      return;
    }
    var principal = price * (1 - downPct / 100);
    if (principal <= 0) {
      out.textContent = formatMoney(0);
      return;
    }
    if (!isFinite(years) || years <= 0 || !isFinite(annual) || annual < 0) {
      out.textContent = '—';
      return;
    }
    var months = Math.round(years * 12);
    var r = annual / 100 / 12;
    var pay;
    if (r === 0) {
      pay = principal / months;
    } else {
      pay = (principal * r) / (1 - Math.pow(1 + r, -months));
    }
    out.textContent = formatMoney(pay);
  }

  var calcBtn = document.getElementById('calc-run');
  if (calcBtn) calcBtn.addEventListener('click', runCalc);
  ['calc-price', 'calc-down', 'calc-years', 'calc-rate'].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) el.addEventListener('input', runCalc);
  });
  runCalc();

  var toTop = document.getElementById('to-top');
  if (toTop) {
    window.addEventListener(
      'scroll',
      function () {
        toTop.hidden = window.scrollY < 400;
      },
      { passive: true }
    );
    toTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
})();
