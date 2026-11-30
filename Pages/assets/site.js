/* Amityville Full Gospel Tabernacle: shared behaviour */
(function () {
  // mobile navigation
  var t = document.querySelector('.nav-toggle'), n = document.getElementById('site-nav');
  if (t && n) t.addEventListener('click', function () {
    var open = n.classList.toggle('open');
    t.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  var C = window.CHURCH || {};

  /* Forms: until a form service is connected, each form opens the visitor's
     email app with the message filled in, addressed to the church. */
  document.querySelectorAll('form[data-subject]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!f.reportValidity()) return;
      var lines = [];
      f.querySelectorAll('input,select,textarea').forEach(function (el) {
        if (!el.name || el.type === 'submit') return;
        if ((el.type === 'checkbox' || el.type === 'radio') && !el.checked) return;
        if (!el.value) return;
        lines.push(el.name + ': ' + el.value);
      });
      var href = 'mailto:' + (C.email || '') + '?subject=' + encodeURIComponent(f.dataset.subject) +
                 '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = href;
      var m = f.querySelector('.form-msg');
      if (m) m.classList.add('show');
    });
  });

  // welcome video: shows the YouTube video set in CHURCH.welcomeVideo, otherwise a "coming soon" panel
  document.querySelectorAll('[data-welcome-video]').forEach(function (box) {
    var id = C.welcomeVideo, seal = (document.querySelector('.brand img') || {}).src || '';
    var assets = seal.replace(/img\/afgt-seal\.png.*$/, '');
    if (C.welcomeVideoFile && !id) {
      box.innerHTML = '<video controls playsinline preload="metadata" poster="' + assets + (C.welcomeVideoPoster || '') + '">' +
        '<source src="' + assets + C.welcomeVideoFile + '" type="video/mp4">Your browser cannot play this video.</video>';
    } else if (id) {
      box.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?rel=0" title="Welcome video from Amityville Full Gospel Tabernacle" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>';
    } else {
      box.innerHTML = '<div class="soon"><img src="' + seal + '" alt=""><strong>Welcome video coming soon</strong>' +
        (C.youtube ? '<a href="' + C.youtube + '" rel="noopener">Watch our services on YouTube</a>' : '') + '</div>';
    }
  });

  // email links
  document.querySelectorAll('[data-church-email]').forEach(function (a) {
    a.href = 'mailto:' + C.email; if (!a.textContent.trim()) a.textContent = C.email;
  });

  var MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  var SHORT = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function parse(d) { var p = d.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function key(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  // weekly services repeat from 2 months back to 12 months ahead
  var events = (window.EVENTS || []).slice();
  (function () {
    var t = new Date(), d = new Date(t.getFullYear(), t.getMonth() - 2, 1), end = new Date(t.getFullYear(), t.getMonth() + 12, 1);
    for (; d < end; d.setDate(d.getDate() + 1)) {
      (window.WEEKLY || []).forEach(function (w) {
        if (d.getDay() === w.day) events.push({ date: key(d), time: w.time, title: w.title, detail: w.detail, colour: w.colour });
      });
    }
  })();
  events.sort(function (a, b) { return a.date === b.date ? (a.time < b.time ? -1 : 1) : (a.date < b.date ? -1 : 1); });
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  // upcoming list (home and events pages)
  document.querySelectorAll('[data-upcoming]').forEach(function (ul) {
    var max = +ul.dataset.upcoming || 3, today = key(new Date());
    var list = events.filter(function (e) { return e.date >= today; }).slice(0, max);
    if (!list.length) { ul.innerHTML = '<li><div></div><div><h3>No upcoming events yet</h3><p>New dates are added each month. Check back soon.</p></div></li>'; return; }
    ul.innerHTML = list.map(function (e) {
      var d = parse(e.date);
      return '<li><div class="ev-date">' + SHORT[d.getMonth()] + '<b>' + d.getDate() + '</b></div><div><h3>' + esc(e.title) +
             '</h3><p>' + esc(e.time || '') + (e.detail ? '. ' + esc(e.detail) : '') + '</p></div></li>';
    }).join('');
  });

  // month calendar
  var cal = document.getElementById('calendar');
  if (cal) {
    var now = new Date(), view = new Date(now.getFullYear(), now.getMonth(), 1);
    var title = document.getElementById('cal-title');
    function draw() {
      var y = view.getFullYear(), m = view.getMonth();
      title.textContent = MONTHS[m] + ' ' + y;
      var start = new Date(y, m, 1 - new Date(y, m, 1).getDay());
      var html = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].map(function (d) { return '<div class="dow">' + d + '</div>'; }).join('');
      for (var i = 0; i < 42; i++) {
        var d = new Date(start.getFullYear(), start.getMonth(), start.getDate() + i), k = key(d);
        var cls = 'day' + (d.getMonth() !== m ? ' out' : '') + (k === key(now) ? ' today' : '');
        var evs = events.filter(function (e) { return e.date === k; }).map(function (e) {
          return '<span class="ev c-' + (e.colour || 'wine') + '" title="' + esc(e.detail || '') + '">' + esc((e.time ? e.time + ' ' : '') + e.title) + '</span>';
        }).join('');
        html += '<div class="' + cls + '"><span class="num">' + d.getDate() + '</span>' + evs + '</div>';
        if (i === 34 && new Date(start.getFullYear(), start.getMonth(), start.getDate() + 35).getMonth() !== m) break;
      }
      cal.innerHTML = html;
    }
    document.getElementById('cal-prev').onclick = function () { view.setMonth(view.getMonth() - 1); draw(); };
    document.getElementById('cal-next').onclick = function () { view.setMonth(view.getMonth() + 1); draw(); };
    draw();
  }

  // announcements
  var notes = document.getElementById('announcements');
  if (notes) {
    notes.innerHTML = (window.ANNOUNCEMENTS || []).map(function (a) {
      var d = parse(a.date);
      return '<article><time datetime="' + a.date + '">' + MONTHS[d.getMonth()] + ' ' + d.getDate() + ', ' + d.getFullYear() +
             '</time><h3>' + esc(a.title) + '</h3><p>' + esc(a.body) + '</p></article>';
    }).join('');
  }
})();
