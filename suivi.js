/* Suivi des démos (Umami, sans cookie, sans pixel).
   - ?moi      → ce navigateur n'est plus compté (Elior) ; ?moi=off pour annuler
   - événements : défilement, sections vues, clics, temps actif */
(function () {
  var q = new URLSearchParams(location.search);
  try {
    if (q.has('moi')) {
      if (q.get('moi') === 'off') localStorage.removeItem('umami.disabled');
      else localStorage.setItem('umami.disabled', '1');
    }
    if (localStorage.getItem('umami.disabled')) return;
  } catch (e) {}

  var demo = location.pathname.split('/').filter(Boolean)[0] || 'catalogue';
  var queue = [];
  function ev(name, data) {
    var d = Object.assign({ demo: demo }, data || {});
    if (window.umami && umami.track) umami.track(name, d);
    else queue.push([name, d]);
  }
  var t = setInterval(function () {
    if (window.umami && umami.track) {
      clearInterval(t);
      queue.splice(0).forEach(function (a) { umami.track(a[0], a[1]); });
    }
  }, 300);
  setTimeout(function () { clearInterval(t); }, 15000);

  /* défilement */
  var paliers = [25, 50, 75, 100], vus = {};
  function onScroll() {
    var h = document.documentElement.scrollHeight - innerHeight;
    var p = h <= 0 ? 100 : Math.round(scrollY / h * 100);
    paliers.forEach(function (s) {
      if (p >= s - 2 && !vus[s]) { vus[s] = 1; ev('defilement:' + s, { pct: s }); }
    });
  }
  addEventListener('scroll', onScroll, { passive: true });

  /* sections vues (au moins 40 % visible pendant 1 s) */
  function nomSection(el) { return el.id || (el.className || '').toString().split(' ')[0] || el.tagName.toLowerCase(); }
  if ('IntersectionObserver' in window) {
    var timers = new WeakMap();
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          timers.set(e.target, setTimeout(function () {
            ev('section:' + nomSection(e.target), { section: nomSection(e.target) });
            io.unobserve(e.target);
          }, 1000));
        } else clearTimeout(timers.get(e.target));
      });
    }, { threshold: 0.4 });
    document.querySelectorAll('section, footer').forEach(function (s) { io.observe(s); });
  }

  /* clics */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a, button');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var texte = (a.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 60);
    var type = 'autre';
    if (a.tagName === 'BUTTON') type = 'bouton';
    else if (/^tel:/i.test(href)) type = 'telephone';
    else if (/^mailto:/i.test(href)) type = 'email';
    else if (/wa\.me|whatsapp/i.test(href)) type = 'whatsapp';
    else if (/opteamize\.ch/i.test(href)) type = 'opteamize';
    else if (/maps\.|google\.[a-z.]+\/maps|goo\.gl\/maps/i.test(href)) type = 'plan';
    else if (/instagram|facebook|tiktok|linkedin/i.test(href)) type = 'reseau';
    else if (/^#/.test(href)) type = 'ancre';
    else if (/\.(pdf|jpe?g|png|webp)$/i.test(href)) type = 'fichier';
    else if (/^https?:/i.test(href)) type = 'lien-externe';
    ev('clic:' + type, { type: type, texte: texte, cible: href.slice(0, 120) });
  }, true);

  /* temps actif (onglet visible) */
  var actif = 0, seuils = [15, 30, 60, 120, 300, 600], idx = 0;
  setInterval(function () {
    if (document.visibilityState !== 'visible') return;
    actif++;
    if (idx < seuils.length && actif >= seuils[idx]) { ev('temps:' + seuils[idx], { secondes: seuils[idx] }); idx++; }
  }, 1000);
})();
