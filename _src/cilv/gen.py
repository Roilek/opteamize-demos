#!/usr/bin/env python3
"""Démo CILV multi-pages, même architecture que cilv.ch.
Régénérer depuis la racine du dépôt : python3 _src/cilv/gen.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "cilv"
BASE_CSS = (Path(__file__).parent / "base.css").read_text(encoding="utf-8")
B = "/cilv/"
MEMBRES = B + "espace-membres/"

# ---------------------------------------------------------------- navigation (identique à cilv.ch)
NAV = [
    ("La CILV", [
        ("Qui sommes-nous ?", "qui-sommes-nous/"),
        ("Le comité", None), ("Le bureau", None),
        ("Historique", "historique/"),
        ("Statuts", None),
        ("Bâtiments", "batiments/"),
        ("Cimetières", "cimetieres/"),
        ("Associations communautaires", None),
        ("Liens utiles", "liens-utiles/"),
        ("Écrivez-nous", "contact/"),
        ("Le mot du président", "le-mot-du-president/"),
        ("Le mot du Rabbin", "le-mot-du-rabbin/"),
    ]),
    ("Horaires", [
        ("Offices des shabbatot", None), ("Offices de la semaine", None), ("Calendrier des fêtes juives", None),
    ]),
    ("Vie juive", [
        ("Cours", "cours/"), ("Bibliothèque", "bibliotheque/"),
        ("Listes des produits cachers", "produits-cachers/"), ("Où passer Shabbat ?", "ou-passer-shabbat/"),
        ("Culture", None), ("Welcome kit", None),
        ("Magasins cacher", "magasins-cacher/"), ("Shalom Magazine", None),
        ("Service social", "service-social/"),
    ]),
    ("Restaurant", "restaurant/"),
    ("Jeunesse", [
        ("CJJL", "cjjl/"), ("Talmud-Thora", None),
        ("Gan Chlomo et l’École Marx", "gan-chlomo/"), ("UEJL", "uejl/"),
    ]),
]

LOCK = '<svg class="lock" viewBox="0 0 16 16" aria-label="réservé aux membres"><path d="M4.5 7V5a3.5 3.5 0 0 1 7 0v2" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="3" y="7" width="10" height="7.5" rx="1.5" fill="currentColor"/></svg>'


def nav_html(current):
    out = []
    for label, sub in NAV:
        if isinstance(sub, str):
            cls = ' class="on"' if current == sub else ""
            out.append(f'<li><a{cls} href="{B}{sub}">{label}</a></li>')
            continue
        items = []
        on = any(s == current for _, s in sub)
        for t, s in sub:
            if s:
                items.append(f'<a href="{B}{s}"{" class=on" if s == current else ""}>{t}</a>')
            else:
                items.append(f'<a class="m" href="{MEMBRES}">{t}{LOCK}</a>')
        out.append(f'<li class="dd"><button type="button"{" class=on" if on else ""} aria-haspopup="true">{label}<span class="chev">▾</span></button><div class="sub">{"".join(items)}</div></li>')
    return "".join(out)


CSS_EXTRA = """
.menu .dd{position:relative}
.menu button{background:none;border:0;font:inherit;font-weight:500;font-size:.93rem;color:var(--ink);cursor:pointer;padding:8px 0;display:flex;gap:6px;align-items:center}
.menu .chev{font-size:.7rem;color:var(--gold)}
.menu a.on,.menu button.on{color:var(--terra)}
.sub{display:none;position:absolute;top:100%;left:-18px;min-width:270px;background:var(--paper);border:1px solid var(--line);border-radius:14px;box-shadow:0 18px 40px rgba(22,34,74,.14);padding:10px;z-index:50}
.sub a{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:8px 12px;border-radius:9px;font-size:.9rem}
.sub a:hover{background:var(--stone)}
.sub a.m{color:var(--muted)}
.lock{width:12px;height:12px;flex:none;opacity:.55}
.dd:hover .sub,.dd:focus-within .sub{display:block}
.membres-btn{font-size:.85rem;font-weight:600;text-decoration:none;color:var(--navy);border:1.5px solid var(--navy);border-radius:999px;padding:9px 16px;display:inline-flex;gap:6px;align-items:center}
.util .lang{color:#fff}

.phero{background:var(--navy-2);color:#dfe3ef;position:relative;overflow:hidden}
.phero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.28}
.phero .wrap{position:relative;padding:58px 0 50px}
.crumb{font-size:.82rem;color:#aeb6cc}
.crumb a{color:var(--gold-2);text-decoration:none}
.phero h1{font-size:clamp(2.2rem,5vw,3.8rem);color:#fff;margin:12px 0 0;max-width:20ch}
.phero p.sub-t{margin:12px 0 0;max-width:60ch;color:#cfd5e4;font-size:1.05rem}
.page{padding:64px 0 90px}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:56px;align-items:start}
.prose>p,.prose>ul,.prose>ol{margin:0 0 16px}
.prose h2{font-size:1.8rem;margin:34px 0 14px}
.prose h2:first-child{margin-top:0}
.prose .lead{font-family:var(--head);font-size:1.35rem;line-height:1.4;color:var(--navy)}
.prose ul{padding-left:20px}
.prose a{color:var(--terra);font-weight:600}
.prose figure{margin:26px 0}
.prose figure img{border-radius:16px;width:100%}
.prose figcaption{font-size:.85rem;color:var(--muted);margin-top:8px}
.aside{position:sticky;top:100px;display:grid;gap:16px}
.acard{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:22px 24px}
.acard h3{font-size:1.25rem;margin-bottom:10px}
.acard p{margin:0 0 8px;font-size:.93rem}
.acard a{color:var(--terra);font-weight:600;text-decoration:none}
.acard.navy{background:var(--navy);color:#dfe3ef;border-color:var(--navy)}
.acard.navy h3{color:#fff}
.acard.navy a{color:var(--gold-2)}
.acard .k{display:block;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);font-weight:700;margin-top:10px}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:44px;border-top:1px solid var(--line);padding-top:24px}
.pn a{text-decoration:none;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.pn a:hover{border-color:var(--gold)}
.pn small{display:block;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.pn b{font-family:var(--head);font-size:1.1rem}
.pn a.n{text-align:right;grid-column:2}
.svc{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.svc a{text-decoration:none;background:var(--paper);border:1px solid var(--line);border-radius:20px;padding:24px 22px;display:flex;flex-direction:column;gap:8px;transition:transform .15s,border-color .15s}
.svc a:hover{transform:translateY(-3px);border-color:var(--gold)}
.svc .ic{width:46px;height:46px;border-radius:12px;background:var(--navy);display:grid;place-items:center;color:var(--gold-2);font-size:1.3rem}
.svc h3{font-size:1.35rem;margin-top:6px}
.svc p{margin:0;font-size:.9rem;color:var(--muted)}
.svc span.go{margin-top:auto;font-weight:600;font-size:.88rem;color:var(--terra)}
.welcome .grid{display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:center}
.welcome img{border-radius:20px;width:100%;aspect-ratio:4/3;object-fit:cover}
.welcome h2{font-size:clamp(2rem,4vw,3rem);margin:10px 0 16px}
.welcome p{margin:0 0 14px;color:#363a4a}
.infos{background:var(--navy);color:#dfe3ef}
.infos .wrap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px;padding:44px 0}
.infos h3{color:#fff;font-size:1.3rem;margin-bottom:8px}
.infos p{margin:0;font-size:.95rem}
.infos a{color:var(--gold-2)}
.cards2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:20px 0}
.lock-page{text-align:center;max-width:620px;margin:0 auto}
.lock-page .big{width:70px;height:70px;margin:0 auto 18px;color:var(--gold)}
.lock-page .actions{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:24px}
.lock-page ul{text-align:left;display:inline-block;margin:18px 0 0}
.footer-nav{display:grid;grid-template-columns:repeat(5,1fr);gap:24px;padding:40px 0 26px;border-bottom:1px solid rgba(255,255,255,.1);margin-bottom:22px}
.footer-nav b{display:block;color:#fff;font-family:var(--head);font-size:1.05rem;margin-bottom:8px}
.footer-nav a{display:block;color:#aeb6cc;text-decoration:none;font-size:.86rem;padding:3px 0}
.footer-nav a:hover{color:#fff}
@media (max-width:1020px){
  .layout,.welcome .grid{grid-template-columns:1fr}
  .aside{position:static}
  .svc{grid-template-columns:1fr 1fr}
  .footer-nav{grid-template-columns:1fr 1fr 1fr}
}
@media (max-width:860px){
  .menu{max-height:calc(100vh - 74px);overflow:auto}
  .menu li{width:100%}
  .menu button{width:100%;justify-content:space-between;font-weight:700;font-size:1rem;padding:4px 0}
  .sub{display:block;position:static;box-shadow:none;border:0;padding:4px 0 6px;min-width:0;background:transparent}
  .sub a{padding:6px 8px}
  .membres-btn{display:none}
}
@media (max-width:640px){
  .svc,.cards2,.infos .wrap,.pn{grid-template-columns:1fr}
  .pn a.n{grid-column:1}
  .footer-nav{grid-template-columns:1fr 1fr}
  .phero .wrap{padding:40px 0 36px}
  .page{padding:44px 0 64px}
}
"""

HEAD = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/cilv/style.css">
<script defer src="https://stats.eliorpap.fr/script.js" data-website-id="c527fc52-5570-4611-a9e8-56e4c7506f9c"></script>
<script defer src="/suivi.js"></script>
</head>
<body>
<div class="demo-banner">Proposition de nouveau site pour la CILV, réalisée par <a href="https://opteamize.ch">Opteamize</a>. Ceci est une démonstration, pas le site officiel.</div>
<div class="util"><div class="wrap"><span>Secrétariat : <a href="tel:+41213417240">+41 21 341 72 40</a> · mardi à jeudi, 9h–12h</span><span><b class="lang">FR</b> · EN</span></div></div>
<header>
  <div class="wrap nav">
    <a class="brand" href="/cilv/">
      <svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#16224a"/><path d="M20 8l10.4 18H9.6zM20 32L9.6 14h20.8z" fill="none" stroke="#e2c27a" stroke-width="1.8" stroke-linejoin="round"/></svg>
      <span><b>CILV</b><small>Communauté Israélite de Lausanne et du Canton de Vaud</small></span>
    </a>
    <button class="burger" aria-label="Menu" onclick="document.querySelector('.menu').classList.toggle('open')">☰</button>
    <ul class="menu">{nav}</ul>
    <a class="membres-btn" href="/cilv/espace-membres/">""" + LOCK + """Espace membre</a>
  </div>
</header>
<main>
"""


def footer():
    cols = []
    for label, sub in NAV:
        if isinstance(sub, str):
            cols.append(f'<div><b>{label}</b><a href="{B}{sub}">Le restaurant O’Centre</a><a href="https://ocentrecilv.ch/" target="_blank" rel="noopener">ocentrecilv.ch</a></div>')
        else:
            links = "".join(f'<a href="{B}{s}">{t}</a>' for t, s in sub if s) or "".join(f'<a href="{MEMBRES}">{t}</a>' for t, s in sub)
            cols.append(f"<div><b>{label}</b>{links}</div>")
    return f"""</main>
<footer>
  <div class="wrap">
    <div class="footer-nav">{''.join(cols)}</div>
    <div class="foot">
      <p>CILV · Avenue Georgette 3, 1001 Lausanne · <a href="{B}adhesion/" style="color:#fff">Demande d’admission</a></p>
      <p class="credit">Démo réalisée par <a href="https://opteamize.ch">Opteamize</a> · Photos et textes © CILV · Ceci n’est pas le site officiel.</p>
    </div>
  </div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- encarts latéraux (comme sur cilv.ch)
SECRETAIRE = """<div class="acard navy"><h3>Secrétaire général</h3><p>Avenue Georgette 3, 1001 Lausanne<br>Case postale 336</p><p><a href="tel:+41213417240">+41 21 341 72 40</a><br><a href="mailto:secretaire.general@cilv.ch">secretaire.general@cilv.ch</a></p></div>"""
HORAIRES = """<div class="acard"><h3>Heures d’ouverture</h3><p><b>Lundi</b> : fermé, permanence téléphonique uniquement</p><p><b>Mardi à jeudi</b> : 9h00 – 12h00</p><p><b>Vendredi et veilles de fêtes</b> : répondeur en cas d’urgence</p></div>"""
RABBIN = """<div class="acard navy"><h3>Le Rabbin</h3><p>Rabbin Eliezer Shai Di Martino</p><p><a href="tel:+41213417243">+41 21 341 72 43</a><br><a href="mailto:rabbin@cilv.ch">rabbin@cilv.ch</a></p><span class="k">Bedeau</span><p>M. Olivier Karsenty<br><a href="tel:+41782611006">+41 78 261 10 06</a><br><a href="mailto:bedeau@cilv.ch">bedeau@cilv.ch</a></p></div>"""
RESTO = """<div class="acard navy"><h3>Restaurant et Centre communautaire</h3><p><a href="tel:+41213417242">+41 21 341 72 42</a></p><span class="k">Horaires</span><p>Lundi–vendredi, 12h00–14h00 (sans réservation)</p><p>En soirée, sur demande, dès 20 convives</p></div>"""
BIBLIO = """<div class="acard navy"><h3>Bibliothèque</h3><p><a href="mailto:bibliotheque@cilv.ch">bibliotheque@cilv.ch</a></p><span class="k">Réservation</span><p>Sur le site de la CILV, inscription obligatoire.</p><span class="k">Retrait et dépôt</span><p>Aux heures d’ouverture de la CILV. Fermé le vendredi après-midi, les fêtes juives et les vacances.</p><p><a href="https://res.cloudinary.com/djdkufwrh/image/upload/v1767195756/cilv/reglement-de-la-bibliothe%CC%80que-7-12-2025.pdf" target="_blank" rel="noopener">Mode d’emploi / règlement (PDF)</a></p></div>"""
JEUNESSE = """<div class="acard navy"><h3>Contact jeunesse</h3><p>Simon Bismuth</p><p><a href="tel:+41796256667">+41 79 625 66 67</a><br><a href="mailto:jeunesse@cilv.ch">jeunesse@cilv.ch</a></p></div>"""
MEMBRE_CTA = """<div class="acard"><h3>Pas encore membre ?</h3><p>Rejoignez la communauté et accédez à toutes les rubriques du site.</p><p><a href="/cilv/adhesion/">Demande d’admission →</a></p></div>"""


def phero(crumbs, title, sub="", img="img/dsc128.jpg"):
    c = " / ".join([f'<a href="{B}">Accueil</a>'] + crumbs)
    s = f'<p class="sub-t">{sub}</p>' if sub else ""
    return f'<section class="phero" style="padding:0"><img src="{B}{img}" alt=""><div class="wrap"><p class="crumb">{c}</p><h1>{title}</h1>{s}</div></section>'


def pn(prev=None, nxt=None):
    a = f'<a href="{B}{prev[1]}"><small>Article précédent</small><b>{prev[0]}</b></a>' if prev else ""
    b = f'<a class="n" href="{B}{nxt[1]}"><small>Prochain article</small><b>{nxt[0]}</b></a>' if nxt else ""
    return f'<div class="pn">{a}{b}</div>'


def article(crumbs, title, body, aside, sub="", img="img/dsc128.jpg", prev=None, nxt=None):
    return (phero(crumbs, title, sub, img)
            + f'<section class="page"><div class="wrap layout"><article class="prose">{body}{pn(prev, nxt)}</article>'
            + f'<aside class="aside">{aside}</aside></div></section>')


PAGES = {}


def page(path, title, desc, nav_key, html):
    PAGES[path] = (title, desc, nav_key, html)


CILV = 'La CILV'
VIE = 'Vie juive'
JEU = 'Jeunesse'

# ---------------------------------------------------------------- ACCUEIL
SVC = [
    ("qui-sommes-nous/", "✡", "La CILV", "Découvrez notre communauté : histoire, bâtiments, cimetières.", "En savoir plus"),
    ("espace-membres/", "◷", "Horaires", "Les horaires des shabbatot, des offices de la semaine et des fêtes.", "Trouver une date"),
    ("cours/", "❦", "Vie juive", "Cours, bibliothèque, cacherout, Shabbat, service social.", "En savoir plus"),
    ("restaurant/", "✻", "Restaurant", "O’Centre, restaurant et traiteur cacher au Centre communautaire.", "Voir le restaurant"),
    ("cjjl/", "☺", "Jeunesse", "École juive, CJJL, étudiants : de 2 ans aux études.", "Trouver une activité"),
]
svc = "".join(f'<a href="{B}{h}"><span class="ic">{i}</span><h3>{t}</h3><p>{p}</p><span class="go">{g} →</span></a>' for h, i, t, p, g in SVC)

HOME = f"""
<section class="hero" style="padding:0;min-height:560px">
  <img src="{B}img/facade.jpg" alt="La façade de la Grande Synagogue de Lausanne" fetchpriority="high" style="object-position:center 35%">
  <div class="wrap">
    <p class="label">Depuis 1910 au cœur de Lausanne</p>
    <h1>Communauté Israélite de Lausanne et du Canton de Vaud</h1>
    <p>Une communauté traditionnelle qui accueille chaleureusement toutes les personnes de confession juive, quels que soient leur sensibilité et le niveau de leur pratique.</p>
  </div>
</section>
<section style="padding:70px 0 40px">
  <div class="wrap">
    <div class="sec-head"><div><p class="label">Services proposés</p><h2>Que cherchez-vous ?</h2></div></div>
    <div class="svc">{svc}</div>
  </div>
</section>
<section class="agenda" style="padding:60px 0;background:transparent;border:0">
  <div class="wrap grid">
    <div><p class="label">À l’agenda</p><h2>Ce qui se passe dans la communauté</h2><p>Conférences, repas, galas et rencontres des associations, directement depuis le calendrier de la CILV.</p><a class="btn" href="{B}contact/">S’inscrire à un événement</a></div>
    <div><ul class="events" id="events">
      <li>Conférence exceptionnelle par Franck Melloul</li>
      <li>Rencontre exceptionnelle d’Ilana Gritzewsky, citoyenne israélo-mexicaine, ancienne otage du Hamas</li>
      <li>Soirée de Gala – Magen David Adom</li>
      <li>Save the date – Brunch solidaire de l’EFIL</li>
      <li>L’EFIL danse la hora 👯🇮🇱👯</li>
      <li>Les repas de l’Âge d’Or</li>
      <li>Marché cadeau de la Wizo</li>
    </ul><p class="live" id="live">Événements publiés sur le calendrier de la CILV.</p></div>
  </div>
</section>
<section class="welcome" style="padding:40px 0 90px">
  <div class="wrap grid">
    <img src="{B}img/dsc43.jpg" alt="L’arche sainte de la Grande Synagogue" loading="lazy">
    <div><p class="label">Bienvenue</p><h2>600 familles, une communauté</h2>
      <p>Notre communauté est une communauté traditionnelle historiquement de rite ashkénaze, forte de 600 familles venues de divers horizons en fonction de l’histoire.</p>
      <p>Elle est reconnue d’intérêt public par la Constitution vaudoise et membre de la Fédération Suisse des Communautés Israélites (FSCI) et de la CICAD.</p>
      <div class="actions" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><a class="btn" href="{B}le-mot-du-president/">Le mot du président</a><a class="btn line" href="{B}adhesion/" style="color:var(--navy) !important">Devenir membre</a></div>
    </div>
  </div>
</section>
<div class="infos"><div class="wrap">
  <div><h3>Avenue Georgette 3</h3><p>1001 Lausanne<br><a href="tel:+41213417240">+41 21 341 72 40</a> · <a href="mailto:secretaire.general@cilv.ch">secretaire.general@cilv.ch</a></p></div>
  <div><h3>Heures d’ouverture de la CILV</h3><p>Lundi : fermé, permanence téléphonique uniquement<br>Mardi à jeudi : 9h00 – 12h00<br>Vendredi et veilles de fêtes : répondeur en cas d’urgence</p></div>
  <div><h3>Grande Synagogue</h3><p>Angle des avenues Juste-Olivier et Florimont, en haut de l’avenue de la Gare. Offices quotidiens à la petite synagogue, entrée par l’avenue Florimont.</p></div>
</div></div>
<script>
(function(){{
  var ul=document.getElementById('events'),live=document.getElementById('live');
  fetch('https://cilvcalendargenerator.vischel.com/wp-json/CILV/v1/events/').then(function(r){{return r.json()}}).then(function(d){{
    var seen={{}},items=[];
    (d||[]).forEach(function(e){{var t=(e.TITRE_EVENT||'').trim();var up=t.replace(/[^A-ZÀ-Ý]/g,'').length,lo=t.replace(/[^a-zà-ÿ]/g,'').length;if(up>lo){{t=t.split(' ').map(function(w){{return /(EFIL|CILV|CJJL|UEJL|WIZO|MDA)/.test(w)?w:w.toLowerCase()}}).join(' ')}}t=t.charAt(0).toUpperCase()+t.slice(1).replace(/–\\s*([a-zà-ÿ])/g,function(m,c){{return '– '+c.toUpperCase()}});var k=t.toLowerCase();if(t&&!seen[k]){{seen[k]=1;items.push(t)}}}});
    if(!items.length)return;
    ul.innerHTML='';
    items.forEach(function(t){{var li=document.createElement('li');li.textContent=t;ul.appendChild(li)}});
    live.textContent='Mis à jour en direct depuis le calendrier de la CILV.';
  }}).catch(function(){{}});
}})();
</script>
"""
page("", "CILV · Communauté Israélite de Lausanne et du Canton de Vaud",
     "Communauté Israélite de Lausanne et du Canton de Vaud : synagogue, offices, vie juive, restaurant cacher, jeunesse. Avenue Georgette 3, 1001 Lausanne.", None, HOME)

# ---------------------------------------------------------------- LA CILV
page("qui-sommes-nous/", "Qui sommes-nous ? · CILV", "La Communauté Israélite de Lausanne et du canton de Vaud.", CILV, article(
    ["La CILV", "Qui sommes-nous ?"], "Qui sommes-nous ?", """
<p class="lead">La Communauté Israélite de Lausanne et du canton de Vaud (ci-après « CILV ») est une association cultuelle constituée conformément aux articles 60 et suivants du Code civil suisse, reconnue en tant qu’institution d’intérêt public au sens de l’article 171 de la Constitution vaudoise.</p>
<p>Son siège se trouve à Lausanne. Elle est membre de la Fédération Suisse des Communautés Israélites (F.S.C.I.) et de la CICAD.</p>
<h2>Elle a pour but</h2>
<div class="buts" style="grid-template-columns:1fr 1fr">
  <div><b>I</b>Contribuer au maintien de l’esprit religieux et de la vie spirituelle selon les principes du judaïsme (Hala’ha), ainsi que sauvegarder et défendre les intérêts juifs.</div>
  <div><b>II</b>Assurer la célébration du culte, le maintien des usages religieux, l’instruction religieuse ainsi que les ensevelissements.</div>
  <div><b>III</b>Créer et soutenir toutes institutions à caractère social et religieux intéressant le judaïsme.</div>
  <div><b>IV</b>Participer au dialogue inter-religieux.</div>
</div>""", SECRETAIRE + HORAIRES, img="img/dsc207.jpg", prev=("Historique", "historique/"), nxt=("Le mot du président", "le-mot-du-president/")))

page("historique/", "Historique · CILV", "L’histoire de la CILV.", CILV, article(
    ["La CILV", "Historique"], "Historique", f"""
<p class="lead">L’histoire de la CILV vous est proposée d’après les livres fort bien faits et très documentés de Madame Anne Weill-Lévy.</p>
<figure><img src="{B}img/historique.jpg" alt="Le livre d’Anne Weill-Lévy sur la CILV" loading="lazy"></figure>
<h2>Deux ouvrages, CHF 60.– les deux tomes</h2>
<ul><li>1848-1948 : La chronique de cent ans de vie communautaire</li><li>La CILV de 1948 à nos jours : les années Vadnaï</li></ul>
<p>Disponibles au secrétariat de la CILV.</p>
<h2>Également</h2>
<ul><li>« La Synagogue de Lausanne », de Ronald Lévy et Eran Shamgar</li><li>Le CD du concert classique du 100e anniversaire de la Synagogue</li></ul>
<p><a href="{B}contact/">Commander un ouvrage →</a></p>
<p>Pour l’histoire de la synagogue elle-même, depuis 1909, voir la page <a href="{B}grande-synagogue/">Grande Synagogue</a>.</p>""",
    SECRETAIRE + HORAIRES, img="img/dsc356.jpg", prev=("Le mot du Rabbin", "le-mot-du-rabbin/"), nxt=("Bâtiments", "batiments/")))

page("le-mot-du-president/", "Le mot du président · CILV", "Le mot du président de la CILV.", CILV, article(
    ["La CILV", "Le mot du président"], "Le mot du président", f"""
<figure style="margin-top:0"><img src="{B}img/president.jpg" alt="Me Elkaim, président de la CILV" loading="lazy"><figcaption>Me Elkaim, président</figcaption></figure>
<p class="lead">C’est avec très grand plaisir que nous vous accueillons sur le site internet de la CILV.</p>
<p>La Communauté Israélite de Lausanne et du canton de Vaud est une association cultuelle reconnue en tant qu’institution d’intérêt public au sens de l’article 171 de la Constitution vaudoise. Son siège est à Lausanne. Elle est membre de la Fédération Suisse des Communautés Israélites (F.S.C.I.).</p>
<p>Notre communauté est une communauté traditionnelle historiquement de rite ashkénaze, forte de 600 familles venues de divers horizons en fonction de l’histoire.</p>
<p>En consultant notre site internet vous pourrez découvrir une grande partie de notre organisation communautaire, et dès que vous serez membre vous pourrez demander un code d’accès personnel qui vous permettra de consulter toutes les pages du site.</p>
<p>Nous vous souhaitons beaucoup de plaisir à surfer sur notre site.</p>
<p style="font-family:var(--head);font-style:italic;color:var(--terra)">Me Elkaim</p>""",
    SECRETAIRE + MEMBRE_CTA, img="img/dsc51.jpg", prev=("Qui sommes-nous ?", "qui-sommes-nous/"), nxt=("Le mot du Rabbin", "le-mot-du-rabbin/")))

page("le-mot-du-rabbin/", "Le mot du Rabbin · CILV", "Message du Rabbin Eliezer Shai Di Martino.", CILV, article(
    ["La CILV", "Le mot du Rabbin"], "Le mot du Rabbin", f"""
<figure style="margin-top:0"><img src="{B}img/rabbin.jpg" alt="Le Rabbin Eliezer Shai Di Martino" loading="lazy"><figcaption>Message de notre Rabbin Eliezer Shai et son épouse Malka Di Martino</figcaption></figure>
<p class="lead">Notre communauté s’inscrit pleinement dans la ligne du judaïsme traditionnel. Elle a à cœur de rester fièrement fidèle aux valeurs et aux préceptes de la Torah transmise au pied du Mont Sinaï.</p>
<p>Elle accueille chaleureusement en son sein toutes les personnes de confession juive, quels que soient leur sensibilité et le niveau de leur pratique religieuse.</p>
<p>Ainsi, elle veille à la vie harmonieuse de ses membres dans un esprit d’ouverture et dans l’amour du prochain. Elle est profondément consciente du rôle fondamental que joue l’État d’Israël dans l’intérêt des communautés juives à travers le monde et entretient à travers lui son lien indéfectible à la terre promise.</p>
<p>Vigoureusement convaincu de ces valeurs, le rabbin se doit d’être un accompagnateur. Il transmet à ses fidèles son savoir, et les aide dans toutes leurs démarches religieuses, de la naissance au décès. Il participe au bon déroulement des offices. Il s’investit dans l’instruction religieuse des enfants et soutient les activités de la jeunesse.</p>
<p>Son état d’esprit est celui d’un rassembleur. Il travaille en étroite collaboration avec les coprésidents et les membres du comité, dans le but de faire progresser la communauté en lui proposant un judaïsme enrichissant.</p>
<p>Conscient de la place privilégiée qu’occupe la CILV dans la vie du canton, il participe à l’épanouissement du dialogue interreligieux.</p>""",
    RABBIN, img="img/dsc43.jpg", prev=("Le mot du président", "le-mot-du-president/"), nxt=("Historique", "historique/")))

BAT = [("grande-synagogue/", "img/dsc207.jpg", "Grande Synagogue", "Inaugurée le 7 novembre 1910, en haut de l’avenue de la Gare."),
       ("centre-communautaire/", None, "Centre communautaire", "Un hôtel particulier de la fin du XIXe siècle, avenue Georgette."),
       ("mikve/", "img/mikve.jpg", "Mikvé", "Le bain rituel, au sous-sol de la Grande Synagogue."),
       ("cimetieres/", "img/dsc235.jpg", "Cimetières", "Bois de Judée et avenue du Château à Prilly, En Vassin à La Tour-de-Peilz.")]


def bat_cards():
    out = []
    for h, img, t, p in BAT:
        top = f'<img src="{B}{img}" alt="{t}" loading="lazy">' if img else '<div class="ph"><span>Avenue Georgette 3</span><b>Le Centre</b><small>Acquis en 1980</small></div>'
        out.append(f'<a class="place" href="{B}{h}" style="text-decoration:none">{top}<div class="in"><h3>{t}</h3><p>{p}</p><p class="meta" style="color:var(--terra);font-weight:600">Lire l’article →</p></div></a>')
    return "".join(out)


page("batiments/", "Bâtiments · CILV", "Les bâtiments de la CILV.", CILV,
     phero(["La CILV", "Bâtiments"], "Bâtiments", "Découvrez nos différents bâtiments.", "img/portes.jpg")
     + f'<section class="page"><div class="wrap"><div class="places" style="grid-template-columns:repeat(4,1fr)">{bat_cards()}</div></div></section>')

page("grande-synagogue/", "Grande Synagogue · CILV", "La Grande Synagogue de Lausanne, inaugurée en 1910.", CILV, article(
    ["La CILV", f'<a href="{B}batiments/">Bâtiments</a>', "Grande Synagogue"], "Grande Synagogue", f"""
<p class="lead">La très belle synagogue de Lausanne est située en haut de l’avenue de la Gare, à l’angle des avenues Juste-Olivier et Florimont.</p>
<p>La grande synagogue est ouverte pour tous les offices de Shabbat et les grandes fêtes. Les offices quotidiens du matin et du soir ont lieu dans une salle dite « la petite synagogue » au sous-sol du bâtiment, entrée par l’avenue Florimont (horaires dans l’<a href="{MEMBRES}">espace membres</a>).</p>
<figure><img src="{B}img/dsc226.jpg" alt="Inscription au-dessus de la porte" loading="lazy"><figcaption>« Ma maison sera appelée une maison de prière pour tous les peuples », gravé au-dessus de l’entrée.</figcaption></figure>
<h2>Historique</h2>
<p>C’est le mardi 9 octobre 1909 que fut posée la première pierre de la synagogue de Lausanne. Son inauguration aura lieu le 7 novembre 1910. À la genèse du projet, on trouve un riche mécène juif de Bordeaux, Daniel Iffla-Osiris qui, en gage de reconnaissance aux Suisses pour l’accueil qu’ils avaient réservé à l’armée de Bourbaki en 1870, laisse par testament certaines sommes à la Ville de Lausanne, dont CHF 50’000.– à remettre à la Communauté Israélite de Lausanne afin qu’elle se construise une synagogue, à l’image de celle de la rue Buffault à Paris.</p>
<p>Le comité devait encore obtenir de l’exécuteur testamentaire, qui n’était autre que l’ancien président de la République Émile Loubet, l’autorisation de construire un édifice moins important, mieux adapté aux besoins locaux. L’accord fut obtenu mais, pour respecter l’esprit du donateur, deux plaques encore visibles aujourd’hui ont été fixées au pied de l’autel : elles rendent un hommage vibrant à toutes les grandes figures du judaïsme ainsi qu’à ceux parmi les Français non-juifs qui ont œuvré pour la défense des droits des Juifs.</p>
<p>C’est sur un terrain entouré de vignes, très excentré, au lieu-dit « En Bellefontaine », que débuta la construction. Sous la première pierre, on déposa une cassette contenant les informations essentielles sur la CIL ainsi que les noms des membres du comité de l’époque présidé par Louis Lob, MM. Isidore Dreyfuss, Lazare Rhein, Michel Lazare et Albert Katz.</p>
<p>L’inauguration fut l’occasion de nombreuses festivités devant un parterre très fourni d’autorités communales, cantonales, judiciaires, religieuses et universitaires. C’est le Grand Rabbin de Genève qui consacra l’édifice.</p>
<p>Aujourd’hui, la synagogue n’a pas changé. Son environnement, lui, s’est modifié : la voici au cœur de la ville, visible de loin et accessible à tout un chacun.</p>
<div class="gal" style="grid-template-columns:repeat(4,1fr);margin-top:28px">
  <img class="w" src="{B}img/dsc128.jpg" alt="La galerie et la rosace" loading="lazy"><img src="{B}img/vitrail.jpg" alt="La rosace" loading="lazy"><img src="{B}img/tables-loi.jpg" alt="Les Tables de la Loi" loading="lazy">
  <img src="{B}img/portes.jpg" alt="Les portes d’entrée" loading="lazy"><img src="{B}img/dsc157.jpg" alt="L’horloge" loading="lazy"><img class="w" src="{B}img/dsc356.jpg" alt="Les coupoles" loading="lazy">
</div>""",
    """<div class="acard navy"><h3>Visite de la Synagogue</h3><p>Les groupes peuvent visiter la synagogue sur rendez-vous auprès du Rabbin Eliezer Shai Di Martino.</p><p><a href="mailto:rabbin@cilv.ch">rabbin@cilv.ch</a><br><a href="mailto:sec-rabbin@cilv.ch">sec-rabbin@cilv.ch</a></p></div>""",
    img="img/dsc207.jpg", prev=("Bâtiments", "batiments/"), nxt=("Centre communautaire", "centre-communautaire/")))

page("centre-communautaire/", "Centre communautaire · CILV", "Le Centre communautaire de la CILV, avenue Georgette.", CILV, article(
    ["La CILV", f'<a href="{B}batiments/">Bâtiments</a>', "Centre communautaire"], "Centre communautaire", f"""
<p class="lead">Le Centre communautaire de la CILV est situé dans un très bel hôtel particulier, acquis en 1980 grâce à un legs et d’autres sources de financement.</p>
<p>Cet ancien hôtel-pension, situé à l’avenue Georgette, c’est-à-dire au cœur même de la ville et à deux pas de la synagogue, représente un des fleurons de l’architecture de la fin du XIXe siècle.</p>
<p>D’importants travaux d’aménagement furent nécessaires. Ainsi, sur quatre niveaux se répartissent les salles pour les activités de la jeunesse, le secrétariat de la CILV, le bureau de la Jeunesse, le restaurant et sa cuisine, des surfaces modulables par parois mobiles pour les réceptions, des salles de classe pour le Talmud-Torah et une grande salle polyvalente pour les réunions, les conférences, des projections et même la célébration d’offices religieux.</p>
<p>« Le Centre », comme disent familièrement les membres, mérite bien son nom : c’est la fourmilière dans laquelle se déroule la quasi-totalité de la vie communautaire. Le <a href="{B}restaurant/">restaurant</a> attire bon nombre d’habitués chaque jour à midi pour un repas strictement cacher. Les nombreuses associations liées à la CILV y tiennent leurs réunions, mais le bonheur est atteint lorsqu’on voit aller et venir la multitude d’enfants qui le fréquentent.</p>
<p>Une vitrine-boutique propose une petite sélection d’objets de culte introuvables ailleurs en ville.</p>""",
    RESTO, img="img/dsc128.jpg", prev=("Grande Synagogue", "grande-synagogue/"), nxt=("Mikvé", "mikve/")))

page("mikve/", "Mikvé · CILV", "Le Mikvé de Lausanne, sur rendez-vous.", CILV, article(
    ["La CILV", f'<a href="{B}batiments/">Bâtiments</a>', "Mikvé"], "Mikvé", f"""
<p class="lead">Le Mikvé (ou Mikva) est un bain rituel utilisé pour les ablutions nécessaires à l’accomplissement des rites de pureté dans le judaïsme.</p>
<p>C’est l’un des piliers de la vie communautaire juive, avec la synagogue, l’école juive, la Yeshiva.</p>
<p>De nos jours, le principal usage du Mikvé est le rituel de purification pour les femmes, après les périodes de menstruation ou d’accouchement, et la veille de leur mariage. L’immersion totale du corps dans l’eau du Mikvé fait aussi partie du processus de conversion au judaïsme. Certains hommes (surtout dans le courant hassidique) vont régulièrement au Mikvé la veille de Chabbat et des fêtes ; d’autres procèdent à une immersion avant la prière du matin.</p>
<p>Les règles très complexes qui régissent le Mikvé sont définies dans le traité homonyme de la Mishnah. L’eau (ou tout au moins la première quantité qui se trouve au fond de la citerne) ne doit pas y avoir été versée : les eaux de pluie sont donc généralement la source la plus utilisée pour initialiser un Mikvé.</p>
<p>On utilise aussi l’eau du Mikvé pour y plonger des ustensiles de cuisine et ainsi les rendre aptes à l’utilisation pour l’alimentation cachère. L’importance d’un Mikvé dans une communauté est telle que, pour financer sa construction, on est même en droit de vendre une synagogue !</p>
<figure><img src="{B}img/mikve.jpg" alt="Le Mikvé de Lausanne" loading="lazy"></figure>
<p>Le Mikvé de Lausanne se trouve au sous-sol de la grande synagogue et a été inauguré par le Grand Rabbin Vadnaï Zal le 11 décembre 1985.</p>""",
    """<div class="acard navy"><h3>Contact</h3><p><a href="mailto:mikve@cilv.ch">mikve@cilv.ch</a><br><a href="https://wa.me/41762208370">+41 76 220 83 70</a></p><p>Sur rendez-vous uniquement, de préférence un ou deux jours à l’avance. Les contacts via WhatsApp sont à privilégier.</p></div>""",
    img="img/vitrail.jpg", prev=("Centre communautaire", "centre-communautaire/"), nxt=("Cimetières", "cimetieres/")))

page("cimetieres/", "Cimetières · CILV", "Les cimetières de la CILV à Prilly et La Tour-de-Peilz.", CILV, article(
    ["La CILV", f'<a href="{B}batiments/">Bâtiments</a>', "Cimetières"], "Cimetières", """
<p class="lead">Au même titre que la synagogue, lieu de culte et d’étude, le cimetière est une des institutions essentielles de toute communauté juive ; son acquisition et son entretien sont un devoir sacré.</p>
<p>À l’aube du XXe siècle, la Communauté Israélite de Lausanne se voyait contrainte d’acheter une nouvelle parcelle à l’avenue du Château à Prilly, sa concession de Montoie arrivant à saturation (les tombes de Montoie seront transférées à Prilly en 1950). La centaine de familles que comptait alors la communauté eut la clairvoyance de prévoir un terrain suffisant pour l’ensemble des Juifs du canton de Vaud pendant tout un siècle.</p>
<p>En 2002, un deuxième cimetière est créé à Prilly, au lieu-dit « Bois de Judée ». Enfin, depuis la fusion avec la Communauté Israélite de Vevey-Montreux en 2008, la CILV administre également le cimetière « En Vassin » de La Tour-de-Peilz, réservé en priorité aux coreligionnaires de la région.</p>
<h2>Inhumations</h2>
<p>Tous les membres de la CILV peuvent être inhumés dans un de ses cimetières, sans paiement ; une place contiguë est éventuellement réservée pour le conjoint survivant. Les personnes juives qui ne sont pas membres peuvent également être inhumées moyennant l’achat d’une concession, dont le prix est fixé par le Comité d’entente avec l’intéressé ou sa famille.</p>
<p>La commission des cimetières organise les obsèques conformément à la tradition et en collaboration avec le Rabbin ; elle règle les questions administratives avec la commune. Un émolument est facturé au titre de frais funéraires. En principe, les funérailles ne peuvent avoir lieu moins de 48 heures après le décès, conformément aux lois civiles.</p>
<p><a href="https://res.cloudinary.com/djdkufwrh/image/upload/v1620968467/cilv/ReglementdescimetieresCILV.pdf" target="_blank" rel="noopener">Règlement des cimetières (PDF)</a> · Recherche de tombes et liste des Jahrzeit : <a href="/cilv/espace-membres/">espace membres</a></p>""",
    """<div class="acard navy"><h3>Adresses des cimetières</h3><span class="k">Bois de Judée</span><p>Route de Cery, 1008 Prilly</p><span class="k">Avenue du Château</span><p>Avenue du Château, 1008 Prilly</p><span class="k">En Vassin</span><p>Chemin de Vassin 27, 1814 La Tour-de-Peilz</p></div>""" + RABBIN,
    img="img/dsc235.jpg", prev=("Mikvé", "mikve/"), nxt=("Liens utiles", "liens-utiles/")))

LIENS = [("Akadem – Le campus numérique juif", "http://www.akadem.org/"), ("B’nai B’rith", "http://www.bnaibritheurope.org/"),
         ("CICAD – Coordination Intercommunautaire Contre l’Antisémitisme et la Diffamation", "https://www.cicad.ch"),
         ("Communauté Israélite du Canton de Neuchâtel", "http://www.cicn.ch/"), ("Fédération Suisse des Communautés Israélites", "https://www.swissjews.ch"),
         ("Fonds National Juif", "http://www.kkl-ch.ch/"), ("Gan Chlomo et l’École Marx", "https://www.gan-chlomo.com"),
         ("Keren Hayessod", "http://www.kh-uia.org.il/"), ("Pro Leysin", "http://www.proleysin.ch/"), ("Wizo", "http://www.wizo.ch/index.php/fr/")]
page("liens-utiles/", "Liens utiles · CILV", "Liens utiles de la CILV.", CILV, article(
    ["La CILV", "Liens utiles"], "Liens utiles",
    '<div class="dir" style="padding:10px 26px">' + "".join(f'<div><span>{t}</span><a href="{u}" target="_blank" rel="noopener">Ouvrir →</a></div>' for t, u in LIENS)
    + '</div><p style="margin-top:16px;color:var(--muted)">Aussi cités : Kyriat Yearim, Yechivah Ets-Haïm, EFIL, Communauté de Fribourg, Fondation Vadnaï, Fonds pour étudiants CH en CH.</p>',
    SECRETAIRE, img="img/dsc157.jpg", prev=("Cimetières", "cimetieres/"), nxt=("Écrivez-nous", "contact/")))

page("contact/", "Contactez-nous · CILV", "Contacter la CILV.", CILV, article(
    ["La CILV", "Contactez-nous"], "Contactez-nous", """
<p class="lead">Vous avez une question concernant notre communauté ? Vous souhaitez obtenir plus d’informations ? Nous sommes là pour y répondre.</p>
<form class="classes" onsubmit="event.preventDefault();this.innerHTML='<h3>Merci !</h3><p>Ceci est une démonstration : votre message n’a pas été envoyé. Écrivez à secretaire.general@cilv.ch.</p>'" style="display:grid;gap:12px">
  <label>Nom et prénom<input required style="width:100%;padding:11px;border:1px solid var(--line);border-radius:10px;font:inherit;margin-top:4px"></label>
  <label>Téléphone<input style="width:100%;padding:11px;border:1px solid var(--line);border-radius:10px;font:inherit;margin-top:4px"></label>
  <label>E-mail<input type="email" required style="width:100%;padding:11px;border:1px solid var(--line);border-radius:10px;font:inherit;margin-top:4px"></label>
  <label>Votre demande<textarea rows="5" required style="width:100%;padding:11px;border:1px solid var(--line);border-radius:10px;font:inherit;margin-top:4px"></textarea></label>
  <button class="btn" style="justify-self:start;cursor:pointer">Envoyer</button>
</form>
<h2>Qui contacter ?</h2>
<div class="dir" style="padding:10px 26px">
  <div><span>Rabbin E. S. Di Martino</span><span><a href="tel:+41213417243">021 341 72 43</a> · <a href="mailto:rabbin@cilv.ch">rabbin@cilv.ch</a></span></div>
  <div><span>Bedeau, M. Olivier Karsenty</span><span><a href="tel:+41782611006">078 261 10 06</a> · <a href="mailto:bedeau@cilv.ch">bedeau@cilv.ch</a></span></div>
  <div><span>Restaurant O’Centre</span><a href="tel:+41213417242">021 341 72 42</a></div>
  <div><span>Service social</span><a href="tel:+41213417244">021 341 72 44</a></div>
  <div><span>Mikvé</span><a href="https://wa.me/41762208370">076 220 83 70</a></div>
  <div><span>Jeunesse</span><a href="mailto:jeunesse@cilv.ch">jeunesse@cilv.ch</a></div>
  <div><span>Événements</span><a href="mailto:events@cilv.ch">events@cilv.ch</a></div>
  <div><span>Bibliothèque</span><a href="mailto:bibliotheque@cilv.ch">bibliotheque@cilv.ch</a></div>
</div>""", SECRETAIRE + HORAIRES, img="img/portes.jpg", prev=("Liens utiles", "liens-utiles/")))

CLASSES = [("12", "260.–"), ("11", "330.–"), ("10", "540.–"), ("9", "740.–"), ("8", "950.–"), ("7", "1’250.–"), ("6", "1’600.–"), ("5", "2’000.–"), ("4", "2’500.–"),
           ("4A", "2’900.–"), ("3", "3’300.–"), ("4B", "4’150.–"), ("4C", "5’200.–"), ("C", "6’200.–"), ("B", "8’000.–"), ("A", "9’500.–"), ("A1", "12’500.–"), ("HC", "15’000.–")]
page("adhesion/", "Demande d’admission · CILV", "Devenir membre de la CILV.", CILV, article(
    ["La CILV", "Demande d’admission"], "Demande d’admission à la CILV", """
<p class="lead">Être membre, c’est participer à la vie de la CILV, bénéficier de ses institutions et accéder à toutes les pages du site.</p>
<ol class="steps">
  <li>Remplissez entièrement le formulaire de demande d’admission, avec une copie de la Ketouba et de votre document d’identité dans le même PDF.</li>
  <li>Choisissez votre classe de cotisation selon votre revenu annuel imposable et votre situation familiale.</li>
  <li>Le président des admissions traite votre demande. La facture de cotisation semestrielle est établie sur la base de cette déclaration.</li>
</ol>
<p>N.B. Art. 3 des statuts : l’admission d’un membre entraîne son admission simultanée comme membre de la Hevrah s’il s’agit d’un homme, de l’Entraide des Femmes Israélites de Lausanne s’il s’agit d’une femme.</p>
<div class="classes"><h3>Classes de cotisation annuelle de base</h3><p>Sans la sécurité ni place(s) à la synagogue. Une finance d’entrée proportionnelle à la classe sera perçue. Aucun enregistrement de classe ne se fait par e-mail ou téléphone.</p>
<div class="cl">""" + "".join(f"<span>Classe {c}<b>{p}</b></span>" for c, p in CLASSES) + """</div><p style="margin:12px 0 0">Classe étudiant(e) également disponible.</p></div>
<p style="margin-top:22px"><a class="btn" href="https://cilv.ch/cilv/adhesion-cilv" style="color:#fff">Remplir la demande d’admission</a></p>""",
    """<div class="acard navy"><h3>Président des admissions</h3><p>Par l’intermédiaire du secrétariat :</p><p><a href="tel:+41213417240">+41 21 341 72 40</a><br><a href="mailto:secretaire.general@cilv.ch">secretaire.general@cilv.ch</a></p></div>""" + HORAIRES,
    img="img/dsc207.jpg"))

# ---------------------------------------------------------------- VIE JUIVE
page("cours/", "Cours · CILV", "Les cours de Torah à la CILV.", VIE, article(
    ["Vie juive", "Cours"], "Cours", """
<p class="lead">Halakha, principes de la foi, Paracha de la semaine : des cours de l’office du matin à l’Oneg Shabbat.</p>
<h2>Rabbin Eliezer Shai Di Martino</h2>
<ul class="tl">
  <li><b>Tous les jours, après l’office du matin</b><span>Halakha journalière, dans la petite synagogue</span></li>
  <li><b>Lundi, après l’office du soir</b><span>Principes de la foi juive, dans la petite synagogue</span></li>
  <li><b>Vendredi soir, après l’office de Shabbat</b><span>Discours sur la Parasha de la semaine, dans la grande synagogue</span></li>
  <li><b>Samedi matin, avant le kiddoush</b><span>Paroles de Torah sur la Parasha, dans la petite synagogue</span></li>
  <li><b>Samedi après-midi, à l’Oneg Shabbat au Centre</b><span>Analyse profonde d’un thème de la Parasha de la semaine (cours sur texte)</span></li>
</ul>
<h2>Rabbin Krief</h2>
<ul class="tl"><li><b>Tous les lundis, après l’office du soir</b><span>&nbsp;</span></li></ul>""",
    RABBIN, img="img/petite-synagogue.jpg", nxt=("Bibliothèque", "bibliotheque/")))

page("bibliotheque/", "Bibliothèque · CILV", "La bibliothèque de la CILV.", VIE, article(
    ["Vie juive", "Bibliothèque"], "Bibliothèque", f"""
<p class="lead">Consultez notre liste de livres, empruntez ou proposez des ouvrages.</p>
<div class="cards2">
  <div class="mini"><h3>Adhésion</h3><p>L’usage de la bibliothèque est réservé à ses membres. Formulaire au Centre communautaire, à la bibliothèque, au secrétariat ou sur simple demande.</p><p><a href="mailto:bibliotheque@cilv.ch">Demander l’adhésion</a></p></div>
  <div class="mini"><h3>Liste des ouvrages</h3><p>Recherche par titre, auteur ou mots-clés.</p><p><a href="{MEMBRES}">Découvrir la liste</a></p></div>
  <div class="mini"><h3>Suggestion d’achat</h3><p>Livre, CD, DVD : proposez un nouvel ouvrage.</p><p><a href="mailto:bibliotheque@cilv.ch">Proposer</a></p></div>
  <div class="mini"><h3>Acquisitions récentes</h3><p>Découvrez nos nouveaux ouvrages.</p><p><a href="{MEMBRES}">Voir les nouveautés</a></p></div>
</div>
<p>Réservation d’un ouvrage : sur le site de la CILV, inscription obligatoire.</p>""",
    BIBLIO, img="img/historique.jpg", prev=("Cours", "cours/"), nxt=("Listes des produits cachers", "produits-cachers/")))

page("produits-cachers/", "Listes des produits cachers · CILV", "Cacherout : l’application Swiss Kosher.", VIE, article(
    ["Vie juive", "Listes des produits cachers"], "Listes des produits cachers", """
<p class="lead">Pour toutes les listes de cacherout, téléchargez l’application Swiss Kosher.</p>
<div class="cards2">
  <a class="mini" href="https://apps.apple.com/il/app/swiss-kosher/id1505734047" target="_blank" rel="noopener" style="text-decoration:none"><h3>Swiss Kosher pour iPhone</h3><p>App Store →</p></a>
  <a class="mini" href="https://play.google.com/store/apps/details?id=il.co.bsx.swisskosher" target="_blank" rel="noopener" style="text-decoration:none"><h3>Swiss Kosher pour Android</h3><p>Google Play →</p></a>
</div>
<p>Pour tout renseignement complémentaire, contactez le Rabbin : <a href="mailto:rabbin@cilv.ch">rabbin@cilv.ch</a>.</p>""",
    RABBIN, img="img/tables-loi.jpg", prev=("Bibliothèque", "bibliotheque/"), nxt=("Où passer Shabbat ?", "ou-passer-shabbat/")))

page("ou-passer-shabbat/", "Où passer Shabbat ? · CILV", "Trouver où passer Shabbat à Lausanne.", VIE, article(
    ["Vie juive", "Où passer Shabbat ?"], "Où passer Shabbat ?", """
<p class="lead">Vous êtes étudiant·e, nouveau membre de la communauté ou simplement de passage à Lausanne et vous ne savez pas où passer Shabbat ?</p>
<p>Prenez contact avec un de nos membres à l’aide de cette adresse e-mail :</p>
<p><a class="btn" href="mailto:secretaire.general@cilv.ch" style="color:#fff">secretaire.general@cilv.ch</a></p>
<p style="margin-top:20px">Les étudiants peuvent aussi rejoindre les shabbats pleins de l’<a href="/cilv/uejl/">UEJL</a>.</p>""",
    SECRETAIRE, img="img/dsc43.jpg", prev=("Listes des produits cachers", "produits-cachers/"), nxt=("Magasins cacher", "magasins-cacher/")))

page("magasins-cacher/", "Magasins cacher · CILV", "Où acheter cacher à Lausanne et dans la région.", VIE, article(
    ["Vie juive", "Magasins cacher"], "Magasins cacher", """
<h2>À Lausanne</h2>
<div class="shops" style="grid-template-columns:1fr 1fr">
  <div class="shop"><b>Butcher by Greg</b><small>Boucherie cacher</small><p>Avenue Juste-Olivier 7, 1006 Lausanne<br><a href="tel:+41213121265">+41 21 312 12 65</a></p></div>
  <div class="shop"><b>Boulangerie Séverine &amp; Luca</b><small>Boulangerie</small><p>Avenue de la Gare 2, 1003 Lausanne<br><a href="tel:+41213126312">021 312 63 12</a></p></div>
  <div class="shop"><b>Coop de Grancy</b><small>Rayon entier de produits cachers</small><p>Boulevard de Grancy 4, 1006 Lausanne</p></div>
  <div class="shop"><b>Coop de Caroline</b><small>Grand rayon, produits froids et congelés</small><p>Rue Caroline 6, 1003 Lausanne</p></div>
  <div class="shop"><b>Sushi Zen</b><small>Sushis cachers</small><p>100 % cacher sous la surveillance de notre Rabbin. Commande uniquement par l’intermédiaire du Centre.</p></div>
  <div class="shop"><b>Tommes de fromage cacher</b><small>Fromage</small><p>Sous la surveillance du Rabbin Michael Kohn de Berne. M. Rubi : <a href="tel:+41794645247">+41 79 464 52 47</a></p></div>
</div>
<p>Coop livre aussi des produits cacher : il suffit d’inscrire « Cacher » dans la recherche sur <a href="https://www.coopathome.ch/fr/search/?text=cacher" target="_blank" rel="noopener">coopathome.ch</a>.</p>
<h2>Genève</h2>
<div class="shops" style="grid-template-columns:1fr 1fr">
  <div class="shop"><b>Lehayim</b><small>Vins et apéritifs</small><p>Route des Jeunes, 1211 Genève · <a href="tel:+41786900122">+41 78 690 01 22</a> · <a href="http://www.lehayim.ch" target="_blank" rel="noopener">lehayim.ch</a></p></div>
  <div class="shop"><b>Zand Sandwicherie</b><small>Livraison de sandwiches</small><p><a href="tel:+41227863737">+41 22 786 37 37</a></p></div>
  <div class="shop"><b>Negev Desert</b><small>Vins &amp; épicerie fine d’Israël</small><p><a href="http://www.negevdesert.ch" target="_blank" rel="noopener">negevdesert.ch</a> · <a href="tel:+41765615165">+41 76 561 51 65</a></p></div>
</div>
<h2>Neuchâtel et La Chaux-de-Fonds</h2>
<div class="shops" style="grid-template-columns:1fr 1fr">
  <div class="shop"><b>Le Fournil de Pierre</b><small>La Chaux-de-Fonds</small><p>Seuls cacher : croissants, pains au chocolat, brioches parisiennes, flûtes. Rue du Parc 29 · <a href="tel:+41329133550">+41 32 913 35 50</a></p></div>
  <div class="shop"><b>Le Panetier</b><small>La Chaux-de-Fonds</small><p>Seuls cacher : brioches nature, pain au sucre, tresses au beurre. Rue du Grenier 12 · <a href="tel:+41329133490">+41 32 913 34 90</a></p></div>
  <div class="shop"><b>Gourmets</b><small>Neuchâtel</small><p>Quelques vins et produits cacher. Rue du Trésor 9 / Rue du Seyon · <a href="tel:+41327251234">+41 32 725 12 34</a></p></div>
</div>
<p style="color:var(--muted);font-size:.9rem">La Chaux-de-Fonds : sous la surveillance du Rabbin de la CICN.</p>
<h2>France voisine</h2>
<div class="shops" style="grid-template-columns:1fr 1fr">
  <div class="shop"><b>Buchinger</b><small>Gaillard</small><p>Alimentation générale, épicerie, viande, volaille, crèmerie et vins. 9 rue des Peupliers, 74240 Gaillard · <a href="http://www.espacecasher.com" target="_blank" rel="noopener">espacecasher.com</a></p></div>
</div>""",
    RABBIN, img="img/dsc62.jpg" if (OUT / "img/dsc62.jpg").exists() else "img/tables-loi.jpg",
    prev=("Où passer Shabbat ?", "ou-passer-shabbat/"), nxt=("Service social", "service-social/")))

page("service-social/", "Service social · CILV", "Le service social de la CILV.", VIE, article(
    ["Vie juive", "Service social"], "Service social", """
<p class="lead">Le Service social de la CILV met à la disposition des membres de la communauté un·e assistant·e social·e professionnel·le, qui travaille dans le respect de l’éthique et du code de déontologie de l’action sociale comme des valeurs juives.</p>
<p>L’assistant·e social·e et les membres de la Commission des Affaires sociales (CAS), avec qui il·elle collabore étroitement, sont soumis à la stricte confidentialité. Le·la président·e de la CAS est membre du comité de la CILV.</p>
<h2>Pour qui ?</h2><p>Prioritairement pour nos coreligionnaires résidant dans le canton de Vaud.</p>
<h2>Pourquoi ?</h2><p>Pour un soutien momentané ou durable, pour des difficultés d’ordre personnel ou familial :</p>
<ul><li>isolement social, solitude</li><li>informations ou démarches administratives</li><li>situation financière précaire, processus de désendettement</li><li>perte d’emploi et problèmes de réinsertion professionnelle</li></ul>
<h2>Pour quoi ?</h2>
<ul><li>écoute, informations, orientation, conseils et soutien</li><li>appui pour des démarches administratives</li><li>aide à l’établissement d’un budget</li><li>relais pour des demandes d’aides financières</li></ul>
<h2>Comment et où ?</h2><p>En s’adressant directement à l’assistant·e social·e ou par l’intermédiaire du Rabbin. Le bureau se trouve au dernier étage du Centre communautaire ; en cas de besoin, l’assistant·e social·e se déplace au domicile.</p>
<h2>Guil Hazahav</h2><p>Des solidarités entre générations : activités jeunes parents, visites d’adolescents chez des seniors à l’occasion des fêtes, avec le responsable de la Jeunesse. Renseignements : Simon, <a href="tel:+41796256667">079 625 66 67</a>.</p>""",
    """<div class="acard navy"><h3>Service social</h3><p>Merci de prendre rendez-vous.</p><p><a href="tel:+41213417244">+41 21 341 72 44</a><br><a href="mailto:servicesocial@cilv.ch">servicesocial@cilv.ch</a></p><span class="k">Horaires</span><p>Mardi : 9h–12h, 14h–16h (rendez-vous à l’extérieur / permanence électronique)<br>Jeudi : 8h30–12h, 13h30–16h30</p></div>""",
    img="img/dsc128.jpg", prev=("Magasins cacher", "magasins-cacher/")))

# ---------------------------------------------------------------- RESTAURANT
page("restaurant/", "Restaurant O’Centre · CILV", "O’Centre, restaurant et traiteur cacher de la CILV.", "Restaurant",
     phero(["Restaurant"], "Restaurant O’Centre", "Restaurant et traiteur cacher au Centre communautaire.", "img/dsc43.jpg")
     + """<section class="page"><div class="wrap layout"><article class="prose">
<div class="resto">
  <p class="label">Restaurant &amp; traiteur cacher</p><h3>Bienvenue chez O’Centre</h3>
  <p>Le restaurant O’Centre et la CILV vous souhaitent la bienvenue et se réjouissent de contribuer à la réussite de vos moments précieux.</p>
  <p>Que vous soyez en famille, entre amis, seul ou dans le cadre d’une rencontre professionnelle, nous vous accompagnons pour tous vos événements : anniversaires, Bar ou Bat Mitzvah, mariages, kiddoushim, fêtes de famille, conférences ou séminaires.</p>
  <p>Notre service traiteur cacher allie fiabilité, qualité et convivialité. Nos équipes imaginent avec vous une expérience sur mesure, sur place, chez vous ou dans le lieu de votre choix. Des salles sont également à votre disposition pour accueillir vos invités.</p>
  <div class="actions"><a class="btn" href="tel:+41213417242">+41 21 341 72 42</a><a class="btn line" href="https://ocentrecilv.ch/" target="_blank" rel="noopener">Ouvrir le site web du restaurant</a></div>
</div></article><aside class="aside">""" + RESTO + "</aside></div></section>")

# ---------------------------------------------------------------- JEUNESSE
page("cjjl/", "CJJL · Centre de la jeunesse juive de Lausanne", "Le CJJL, pour les 5 à 18 ans.", JEU, article(
    ["Jeunesse", "CJJL"], "Centre de la jeunesse juive de Lausanne", """
<p class="lead">Le CJJL est un centre ouvert aux enfants de 5 à 18 ans. Différentes activités sont organisées selon les tranches d’âge, durant toute l’année.</p>
<h2>Notre but</h2><p>Être le lieu de rencontre de toute la jeunesse juive de Lausanne, à travers différentes activités ludiques mais aussi culturelles.</p>
<h2>Notre mission</h2><p>Que les enfants s’amusent !!! Tout en faisant passer un message, qu’il soit moral, éducatif, historique ou « juif », de manière ludique et pédagogique. Mettre toujours au centre de nos programmes notre histoire et notre pays : Israël.</p>
<h2>Les activités du mouvement</h2><p>Des activités tous les mercredis à partir de 15h00, ainsi qu’un dimanche dans le mois des sorties pour les différentes tranches d’âge. Rejoins le mouvement, fais-toi de nouveaux amis, pars à la rencontre de ton identité juive et découvre les valeurs du CJJL en t’amusant.</p>
<h2>Mes premières colos</h2><p>Chaque été, automne et hiver, participe aux camps du CJJL pour une ou deux semaines de folie avec tes amis et tes animateurs préférés.</p>
<h2>Nos valeurs</h2>
<div class="buts" style="grid-template-columns:1fr 1fr">
  <div><b>Judaïsme</b>La transmission du judaïsme basée sur les préceptes halakhiques, en respectant les familles moins pratiquantes.</div>
  <div><b>Leadership</b>Développer son esprit critique, son sens de l’argumentation et d’analyse pour réaliser de grands projets.</div>
  <div><b>Culture</b>Renforcer ses connaissances en art, en actualité et par les échanges culturels pour s’ouvrir au monde.</div>
  <div><b>Loisirs</b>Sorties, cours, séjours, colonies, centre aéré, Chabbat plein : s’éclater et faire de belles rencontres.</div>
  <div><b>Engagement</b>S’investir dans la vie communautaire dans un esprit d’entraide, de partage et d’enrichissement personnel.</div>
</div>
<p style="margin-top:20px">Programme détaillé, camps et vidéos : <a href="/cilv/espace-membres/">espace membres</a>.</p>""",
    JEUNESSE, img="img/dsc51.jpg", prev=("Gan Chlomo et l’École Marx", "gan-chlomo/"), nxt=("UEJL", "uejl/")))

page("gan-chlomo/", "Gan Chlomo et l’École Marx · CILV", "École juive de Lausanne, de 2 à 10 ans.", JEU, article(
    ["Jeunesse", "Gan Chlomo et l’École Marx"], "Gan Chlomo et l’École Marx", """
<p class="lead">Une école de vie pour vos enfants, de 2 ans à 10 ans.</p>
<p>L’Association, fondée en 1980, s’est fixé pour but de donner à chaque famille juive la possibilité d’offrir à ses enfants un enseignement intégrant les disciplines juives aux programmes officiels, tant au jardin d’enfants que dans les classes primaires.</p>
<p>Son ambition est de continuer à réunir des élèves issus de milieux de toutes tendances religieuses, en harmonie avec le cadre familial dans lequel ils évoluent et avec les convictions personnelles de chacun.</p>
<p>Le Gan Chlomo et l’École Marx proposent des activités éducatives permettant aux enfants de développer toutes leurs capacités et de s’épanouir dans une ambiance motivante et stimulante. L’accent est mis sur la connaissance du riche patrimoine culturel juif et de l’hébreu moderne, dans un climat d’ouverture et de tolérance.</p>
<p>Des éducatrices et des enseignants diplômés et expérimentés, dont certains présents depuis la création de l’Association, offrent aux élèves un enseignement de haut niveau.</p>
<p><b>Aucun enfant ne doit être empêché de fréquenter l’école juive pour des raisons financières.</b> Chaque situation est examinée en toute discrétion et trouve une réponse satisfaisante pour les intéressés.</p>""",
    """<div class="acard navy"><h3>École juive</h3><p><a href="tel:+41213202349">+41 21 320 23 49</a><br><a href="mailto:infosgan@gmail.com">infosgan@gmail.com</a></p><p><a href="https://www.gan-chlomo.com" target="_blank" rel="noopener">www.gan-chlomo.com</a></p></div>""",
    img="img/dsc128.jpg", nxt=("CJJL", "cjjl/")))

page("uejl/", "UEJL · Union des étudiants juifs de Lausanne", "L’Union des étudiants juifs de Lausanne.", JEU, article(
    ["Jeunesse", "UEJL"], "Union des étudiants juifs de Lausanne", """
<p class="lead">L’UEJL a été fondée pour réunir les étudiants lausannois et offrir un accueil chaleureux à tous les nouveaux arrivants, de passage ou installés pour plus longtemps.</p>
<p>L’UEJL organise des activités festives et conviviales régulières qui permettent aux jeunes de se rencontrer et de tisser de vrais liens avec la communauté : soirées, repas, shabbats pleins, et même des matchs de basketball chaque semaine.</p>
<p>Nous prenons aussi contact avec les étudiants et les familles lausannoises pour trouver un endroit où passer les fêtes pour tous ceux qui seraient seuls.</p>
<h2>Nos événements passés</h2>
<div class="uejl" style="grid-template-columns:1fr 1fr">
  <div><small>1er janvier 2025</small><b>Hanouka à l’EPFL</b>20 étudiants réunis en fin de journée dans un auditoire de l’EPFL pour allumer les bougies. Nous avons prié, chanté et mangé de délicieux soufganioth. Évidemment, on remet ça l’année prochaine !</div>
  <div><small>9–12 février 2025</small><b>Ski trip UEJL-CIG-Babaït</b>Lausanne, Genève (CIG) et Lyon (Babaït) : 45 étudiants dans un chalet aux Portes du Soleil. Raquettes, deux jours de ski, karaoké, soirée hypnotiseur et feu d’artifice.</div>
  <div><small>28 février 2025</small><b>Shabbat provençal</b>Le nouveau responsable cuisine du Centre a accueilli 25 étudiants avec tapenade, anchoïade, daube et fougasse à la fleur d’oranger.</div>
  <div><small>2 mars 2025</small><b>Lâcher de ballons orange</b>En hommage à tous les otages morts, à travers la mémoire de Kfir et Ariel Bibas, après l’office de Minha, avec les fidèles présents.</div>
</div>""",
    """<div class="acard navy"><h3>Contact UEJL</h3><p><a href="tel:+41213417248">+41 21 341 72 48</a></p></div>""" + JEUNESSE,
    img="img/dsc356.jpg", prev=("CJJL", "cjjl/")))

# ---------------------------------------------------------------- ESPACE MEMBRES
page("espace-membres/", "Espace membres · CILV", "Rubriques réservées aux membres de la CILV.", None,
     phero(["Espace membres"], "Espace membres", "", "img/portes.jpg")
     + f"""<section class="page"><div class="wrap lock-page">
<div class="big">{LOCK.replace('class="lock"', 'style="width:70px;height:70px"')}</div>
<h2 style="font-size:2.2rem">Page réservée aux membres de la CILV</h2>
<p>Ces rubriques sont accessibles avec votre code d’accès personnel :</p>
<ul><li>Horaires : offices des shabbatot, offices de la semaine, calendrier des fêtes juives</li><li>Le comité, le bureau, les statuts, les associations communautaires</li><li>Culture, Welcome kit, Shalom Magazine</li><li>Talmud-Thora et programme détaillé de la jeunesse</li><li>Liste des Jahrzeit et recherche de tombes</li></ul>
<div class="actions"><a class="btn" href="https://cilv.ch/" style="color:#fff">Se connecter</a><a class="btn line" href="{B}adhesion/" style="color:var(--navy) !important">Devenir membre</a></div>
<p style="margin-top:22px;color:var(--muted)">Vous souhaitez participer à un office ? <a href="{B}contact/" style="color:var(--terra);font-weight:600">Écrivez-nous</a>.</p>
</div></section>""")


def build():
    (OUT / "style.css").write_text(BASE_CSS + CSS_EXTRA, encoding="utf-8")
    for path, (title, desc, key, html) in PAGES.items():
        d = OUT / path
        d.mkdir(parents=True, exist_ok=True)
        nav = nav_html(path)
        (d / "index.html").write_text(HEAD.format(title=title, desc=desc, nav=nav) + html + footer(), encoding="utf-8")
    print(len(PAGES), "pages")


if __name__ == "__main__":
    build()
