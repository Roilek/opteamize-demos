#!/usr/bin/env python3
"""Démo Les Remorques du Moulin SA (Ependes VD), multi-pages, même architecture que lesremorquesdumoulin.ch.
Régénérer depuis la racine du dépôt : python3 _src/remorques-du-moulin/gen.py
Images : python3 _src/remorques-du-moulin/images.py <dossier des originaux Wix>
Textes repris de leur site (content-wix.json) ; fiches promo retranscrites depuis leurs affiches.
"""
import html, json
from collections import Counter
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "remorques-du-moulin"
B = "/remorques-du-moulin/"
C = json.loads((HERE / "content-wix.json").read_text(encoding="utf-8"))
E = html.escape

TEL = "024 435 18 80"
TEL_HREF = "tel:+41244351880"
MAIL = "info@rdmsa.ch"
ADR = "Chemin des Serres 7, 1434 Ependes VD"
MAPS = "https://www.google.com/maps/search/?api=1&query=Les+Remorques+du+Moulin+SA+Chemin+des+Serres+7+1434+Ependes"
FB = "https://www.facebook.com/Les-Remorques-du-Moulin-SA-107939044160792/"


# ---------------------------------------------------------------- images (ids Wix -> fichiers webp)
def short(i):
    return "w" + i.split("_")[1][:10]


def img(prefix):
    """Fichier local à partir du début de l'id Wix (ex. 'b05d3a7e')."""
    if not prefix[0].isalnum() or "-" in prefix:
        return f"{B}img/{prefix}.webp"
    return f"{B}img/w{prefix[:10]}.webp"


_count = Counter(i for v in C.values() for i, a in v["imgs"])
COMMON = {i for i, n in _count.items() if n >= 5}
SKIP_ALT = ("logo", "social icon", "capture.png", "bwtrailers", "böckmann logo", "ifor williams trailers")


def gallery_imgs(page, skip=(), only=None):
    out = []
    for i, a in C[page]["imgs"]:
        if i in COMMON or any(s in a.lower() for s in SKIP_ALT) or i in out:
            continue
        if any(i.startswith("e61787_" + s) for s in skip):
            continue
        if only and not any(i.startswith("e61787_" + s) for s in only):
            continue
        f = OUT / "img" / f"{short(i)}.webp"
        if not f.exists():
            continue
        w, h = Image.open(f).size
        if w < 420 or w / h > 2.6:  # logos et bandeaux
            continue
        out.append((i, a))
    return out


def caption(a):
    a = a.rsplit(".", 1)[0] if a.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".avif")) else a
    a = a.replace("_edited", "").replace("_", " ").strip()
    return "" if (a.upper().startswith(("IMG", "DSC", "2014", "2019", "2022", "2023")) or a[:3].isdigit() or len(a) > 70) else a


def gallery(page, title="Galerie photos", skip=(), only=None, sub=""):
    items = gallery_imgs(page, skip, only)
    if not items:
        return ""
    figs = "".join(
        f'<figure><a href="{B}img/{short(i)}.webp" class="lb" data-cap="{E(caption(a))}"><img loading="lazy" src="{B}img/{short(i)}.webp" alt="{E(caption(a) or title)}"></a>'
        + (f"<figcaption>{E(caption(a))}</figcaption>" if caption(a) else "") + "</figure>"
        for i, a in items)
    return f'<section class="block"><div class="wrap"><h2 class="h2">{title}</h2>{f"<p class=lead>{sub}</p>" if sub else ""}<div class="gal">{figs}</div></div></section>'


# ---------------------------------------------------------------- navigation (reprend leur menu)
REM = [
    ("Toutes nos remorques", "remorques/"),
    ("Vans à chevaux Böckmann", "remorques/vans-chevaux/"),
    ("Remorque bagagère sans frein", "remorques/bagageres/"),
    ("Remorque plateau / bagagères freinées", "remorques/plateaux/"),
    ("Remorque basculante – bennes", "remorques/basculantes/"),
    ("Porte-voiture", "remorques/porte-voiture/"),
    ("Transport d’engins", "remorques/transport-engins/"),
    ("Remorque bateau", "remorques/bateau/"),
    ("Remorque fermée / fourgon", "remorques/fourgons/"),
    ("Porte-moto", "remorques/porte-moto/"),
    ("Remorque bâchée", "remorques/bachees/"),
    ("Bétaillères", "remorques/betailleres/"),
    ("Remorque sur mesure", "remorques/sur-mesure/"),
]
ATE = [
    ("Réparations et expertises", "atelier/"),
    ("Liquidations pièces", "atelier/liquidations-pieces/"),
    ("Plaques d’aluminium", "atelier/plaques-aluminium/"),
    ("Rampes", "atelier/rampes/"),
]
NAV = [
    ("Accueil", ""),
    ("Semaines folles", "semaines-folles/"),
    ("Remorques", REM),
    ("Occasions", "occasions/"),
    ("Actions", "actions/"),
    ("Location", "location/"),
    ("Atelier", ATE),
    ("Conseils", "conseils/"),
    ("Contact", "contact/"),
]


def nav_html(cur):
    out = []
    for label, sub in NAV:
        if isinstance(sub, str):
            on = (cur == sub) or (sub and cur.startswith(sub))
            out.append(f'<li><a{" class=on" if on else ""} href="{B}{sub}">{label}</a></li>')
            continue
        on = any(cur == s for _, s in sub)
        links = "".join(f'<a href="{B}{s}"{" class=on" if s == cur else ""}>{t}</a>' for t, s in sub)
        out.append(f'<li class="dd{" on" if on else ""}"><button type="button" aria-expanded="false">{label}<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button><div class="sub">{links}</div></li>')
    return "".join(out)


# ---------------------------------------------------------------- gabarit
CSS = r"""
:root{--ink:#1c1c1a;--ink2:#2b2a27;--or:#f08c00;--or-d:#c96f00;--or-l:#fff3e0;--paper:#f6f4ef;--card:#fff;--line:#e4dfd5;--muted:#69655d;--ok:#1f7a3f;--red:#c62f22;--r:14px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Barlow",system-ui,sans-serif;color:var(--ink);background:var(--paper);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
h1,h2,h3,.h2{font-family:"Barlow Condensed","Barlow",sans-serif;font-weight:700;line-height:1.05;letter-spacing:.005em;margin:0}
.h2{font-size:clamp(1.9rem,3.6vw,2.6rem);text-transform:uppercase;margin-bottom:14px}
.lead{font-size:1.1rem;color:var(--muted);max-width:760px;margin:0 0 26px}
.demo-banner{background:#ffd84d;color:#1c1c1a;font-size:.86rem;text-align:center;padding:7px 14px;font-weight:600}
.demo-banner a{color:inherit}
.util{background:var(--ink);color:#d9d5cc;font-size:.88rem}
.util .wrap{display:flex;gap:18px;justify-content:space-between;align-items:center;padding-top:7px;padding-bottom:7px;flex-wrap:wrap}
.util a{color:#fff;text-decoration:none;font-weight:600}
.util .open{color:#9be3a8}.util .closed{color:#ffb4a8}
header.site{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50}
.nav{display:flex;align-items:center;gap:14px;min-height:74px}
.menu>li>a,.menu>li>button{padding:10px 9px!important}
.brand img{height:46px;width:auto}
.menu{list-style:none;display:flex;gap:2px;margin:0 0 0 auto;padding:0;align-items:center}
.menu>li>a,.menu>li>button{display:flex;align-items:center;gap:5px;padding:10px 11px;border-radius:9px;text-decoration:none;font-weight:600;font-size:.98rem;white-space:nowrap;background:none;border:0;font-family:inherit;color:inherit;cursor:pointer}
.menu>li>a:hover,.menu>li>button:hover{background:var(--paper)}
.menu>li>a.on,.menu>li.on>button{color:var(--or-d)}
.menu svg{width:12px;height:12px}
.dd{position:relative}
.dd .sub{display:none;position:absolute;top:100%;left:0;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 14px 40px rgba(0,0,0,.12);padding:8px;min-width:290px;z-index:60}
.dd:hover .sub,.dd.open .sub{display:block}
.dd .sub a{display:block;padding:8px 12px;border-radius:8px;text-decoration:none;font-weight:500}
.dd .sub a:hover,.dd .sub a.on{background:var(--or-l);color:var(--or-d)}
.cta-tel{background:var(--or);color:#fff;text-decoration:none;font-weight:700;padding:10px 16px;border-radius:999px;white-space:nowrap}
.cta-tel:hover{background:var(--or-d)}
.burger{display:none;margin-left:auto;background:none;border:1px solid var(--line);border-radius:10px;font-size:1.3rem;padding:6px 12px}
@media (max-width:1080px){
 .burger{display:block}.cta-tel{display:none}
 .menu{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;flex-direction:column;align-items:stretch;padding:10px 16px 18px;border-bottom:1px solid var(--line);max-height:80vh;overflow:auto}
 .menu.open{display:flex}
 .dd .sub{position:static;box-shadow:none;border:0;padding:0 0 0 12px;min-width:0}
 .dd:hover .sub{display:none}.dd.open .sub{display:block}
}
/* héros */
.hero{position:relative;color:#fff;background:#222 center/cover no-repeat;min-height:560px;display:flex;align-items:flex-end}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.78) 100%)}
.hero .wrap{position:relative;padding-top:80px;padding-bottom:56px;width:100%}
.hero .kick{display:inline-block;background:var(--or);color:#fff;font-weight:700;padding:5px 12px;border-radius:999px;font-size:.88rem;letter-spacing:.04em;text-transform:uppercase}
.hero h1{font-size:clamp(2.8rem,7vw,5.4rem);text-transform:uppercase;margin:14px 0 10px;max-width:900px}
.hero p{font-size:1.2rem;max-width:640px;margin:0 0 24px;color:#f1eee8}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--or);color:#fff;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:999px;border:2px solid var(--or)}
.btn:hover{background:var(--or-d);border-color:var(--or-d)}
.btn.ghost{background:transparent;border-color:rgba(255,255,255,.8)}
.btn.ghost:hover{background:rgba(255,255,255,.12)}
.btn.dark{background:var(--ink);border-color:var(--ink)}
.btn.line{background:transparent;color:var(--ink);border-color:var(--ink)}
.facts{background:var(--ink);color:#fff}
.facts .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:0}
.facts div{padding:22px 18px;border-left:1px solid #3a3935}
.facts div:first-child{border-left:0}
.facts b{display:block;font-family:"Barlow Condensed";font-size:1.7rem;color:var(--or)}
.facts span{color:#cfcabf;font-size:.95rem}
@media (max-width:760px){.facts .wrap{grid-template-columns:1fr 1fr}.facts div:nth-child(3){border-left:0}.facts div{border-top:1px solid #3a3935}}
/* sections */
.block{padding:64px 0}
.block.alt{background:#fff}
.block.dark{background:var(--ink);color:#fff}.block.dark .lead{color:#cfcabf}
.cats{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px}
.cat{position:relative;border-radius:var(--r);overflow:hidden;background:#ddd;aspect-ratio:4/3;text-decoration:none;color:#fff;display:block}
.cat img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
.cat:hover img{transform:scale(1.05)}
.cat span{position:absolute;left:0;right:0;bottom:0;padding:40px 14px 12px;background:linear-gradient(transparent,rgba(0,0,0,.8));font-family:"Barlow Condensed";font-weight:700;font-size:1.35rem;text-transform:uppercase;line-height:1.05}
.split{display:grid;grid-template-columns:1.1fr .9fr;gap:44px;align-items:center}
.split.rev{grid-template-columns:.9fr 1.1fr}
@media (max-width:860px){.split,.split.rev{grid-template-columns:1fr}}
.ph{border-radius:var(--r);overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:12px}.duo img{border-radius:var(--r);aspect-ratio:4/3;object-fit:cover;width:100%}
.prose p{margin:0 0 14px}.prose ul{margin:0 0 14px;padding-left:20px}.prose li{margin:4px 0}
.prose h3{font-size:1.5rem;margin:26px 0 8px;text-transform:uppercase}
.svc{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.svc a,.svc div.s{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px;text-decoration:none;display:block}
.svc a:hover{border-color:var(--or)}
.svc b{display:block;font-family:"Barlow Condensed";font-size:1.45rem;text-transform:uppercase;margin-bottom:6px}
.svc p{margin:0;color:var(--muted)}
.svc .price{color:var(--or-d);font-weight:700}
.brands{display:flex;flex-wrap:wrap;gap:26px;align-items:center;justify-content:center}
.brands img{height:54px;width:auto;object-fit:contain;filter:grayscale(.1)}
.news{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center;background:#fff;border-radius:var(--r);border:1px solid var(--line);overflow:hidden}
.news img{width:100%;height:100%;object-fit:cover}
.news div{padding:28px}
@media (max-width:760px){.news{grid-template-columns:1fr}}
.tag{display:inline-block;background:var(--or-l);color:var(--or-d);font-weight:700;font-size:.8rem;text-transform:uppercase;letter-spacing:.05em;padding:4px 10px;border-radius:999px;margin-bottom:10px}
/* page intérieure */
.phero{background:var(--ink) center/cover no-repeat;color:#fff;position:relative}
.phero::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,20,18,.92),rgba(20,20,18,.55))}
.phero .wrap{position:relative;padding-top:54px;padding-bottom:46px}
.crumbs{font-size:.88rem;color:#cfcabf;margin-bottom:12px}.crumbs a{color:#fff}
.phero h1{font-size:clamp(2.3rem,5vw,3.8rem);text-transform:uppercase}
.phero p{max-width:720px;color:#e9e5dc;font-size:1.12rem;margin:12px 0 0}
.note{font-size:.88rem;color:var(--muted);border-left:3px solid var(--or);padding:6px 12px;background:#fff;border-radius:0 8px 8px 0;margin:18px 0}
/* galerie */
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.gal figure{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.gal a{display:block;aspect-ratio:16/10;background:#fff}
.gal img{width:100%;height:100%;object-fit:contain}
.gal figcaption{padding:8px 12px;font-size:.9rem;font-weight:600;border-top:1px solid var(--line)}
/* fiches produit */
.prods{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:20px}
.prod{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column}
.prod .pi{position:relative;aspect-ratio:16/10;background:#f1efe9;overflow:hidden}
.prod .pi img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.prod .badge{position:absolute;top:12px;left:12px;background:var(--red);color:#fff;font-weight:800;padding:5px 11px;border-radius:999px;font-size:.9rem}
.prod .brandb{position:absolute;top:12px;right:12px;background:rgba(255,255,255,.92);font-weight:700;font-size:.78rem;padding:4px 10px;border-radius:999px;text-transform:uppercase;letter-spacing:.04em}
.prod .pb{padding:18px 20px 20px;display:flex;flex-direction:column;flex:1}
.prod h3{font-size:1.55rem;text-transform:uppercase}
.prod .sub{color:var(--muted);font-weight:600;margin:2px 0 10px}
.specs{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;margin:6px 0 12px;font-size:.95rem}
.specs div{border-bottom:1px dashed var(--line);padding-bottom:4px}
.specs dt{color:var(--muted);font-size:.8rem;text-transform:uppercase;letter-spacing:.04em}
.specs dd{margin:0;font-weight:700}
.prod ul{margin:0 0 12px;padding-left:18px;font-size:.95rem}.prod li{margin:2px 0}
.prod details{margin:0 0 12px;font-size:.95rem}.prod summary{cursor:pointer;font-weight:700;color:var(--or-d)}
.pricebox{margin-top:auto;background:var(--paper);border-radius:12px;padding:12px 14px}
.pricebox s{color:var(--muted)}
.pricebox .now{font-family:"Barlow Condensed";font-weight:700;font-size:2rem;color:var(--red);line-height:1.1}
.pricebox small{display:block;color:var(--muted)}
.prod .act{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
.prod .act a{flex:1;text-align:center;text-decoration:none;font-weight:700;padding:10px;border-radius:10px;border:2px solid var(--ink);font-size:.95rem}
.prod .act a.p{background:var(--ink);color:#fff}
.prod.sold{opacity:.72}.prod.sold .pi img{filter:grayscale(1)}
.prod.sold .badge{background:var(--ink)}
.fine{font-size:.85rem;color:var(--muted);margin-top:18px}
/* location */
.rent{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:20px}
.tarifs{width:100%;border-collapse:collapse;font-size:.95rem;margin-top:auto}
.tarifs td{padding:6px 0;border-bottom:1px solid var(--line)}.tarifs td:last-child{text-align:right;font-weight:700}
.rules{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}
.rules div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.rules b{display:block;margin-bottom:4px}
/* specs listes texte */
.cards3{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}
.spec{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px 20px}
.spec h3{font-size:1.3rem;text-transform:uppercase;margin-bottom:8px}
.spec p{margin:4px 0}.spec .pr{font-weight:700;color:var(--or-d);margin-top:8px}
/* infos */
.info{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.info>div{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px}
.info h3{font-size:1.4rem;text-transform:uppercase;margin-bottom:10px}
.info p{margin:4px 0}.info a{font-weight:700;color:var(--or-d);text-decoration:none}
.hours{width:100%;border-collapse:collapse}.hours td{padding:5px 0;border-bottom:1px solid var(--line);vertical-align:top}.hours td:last-child{text-align:right}
.hours tr.today td{font-weight:800;color:var(--or-d)}
@media (max-width:860px){.info{grid-template-columns:1fr}}
.vids{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.vids figure{margin:0}.vids video{width:100%;aspect-ratio:16/9;background:#000;border-radius:12px}
.vids figcaption{font-weight:700;margin-top:8px}
@media (max-width:760px){.vids{grid-template-columns:1fr}}
.faq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}
.faq summary{cursor:pointer;font-weight:700;font-size:1.08rem}
.faq details[open] summary{color:var(--or-d);margin-bottom:8px}
form.demo{display:grid;gap:12px;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px}
form.demo input,form.demo textarea,form.demo select{font:inherit;padding:11px 12px;border:1px solid var(--line);border-radius:10px;width:100%}
form.demo button{font:inherit;font-weight:700;background:var(--or);color:#fff;border:0;border-radius:999px;padding:12px}
.ok{display:none;color:var(--ok);font-weight:700}
/* pied */
footer{background:var(--ink);color:#cfcabf;margin-top:0}
footer .wrap{padding-top:48px;padding-bottom:30px}
.fgrid{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:28px}
footer b{color:#fff;font-family:"Barlow Condensed";text-transform:uppercase;font-size:1.2rem;display:block;margin-bottom:8px}
footer a{color:#fff;text-decoration:none;display:block;margin:4px 0}
footer a:hover{color:var(--or)}
footer .logo{background:#fff;border-radius:10px;padding:8px 10px;display:inline-block;margin-bottom:10px}
footer .logo img{height:40px}
.credit{border-top:1px solid #3a3935;margin-top:30px;padding-top:16px;font-size:.85rem}
.credit a{display:inline;color:var(--or)}
@media (max-width:860px){.fgrid{grid-template-columns:1fr 1fr}}
@media (max-width:520px){.fgrid{grid-template-columns:1fr}.hero{min-height:500px}.block{padding:46px 0}}
/* visionneuse */
#lb{position:fixed;inset:0;background:rgba(0,0,0,.9);display:none;align-items:center;justify-content:center;z-index:100;padding:20px;flex-direction:column}
#lb.on{display:flex}#lb img{max-height:84vh;max-width:96vw;border-radius:8px;background:#fff}
#lb p{color:#fff;margin:10px 0 0;font-weight:600}
#lb button{position:absolute;top:14px;right:18px;font-size:2rem;color:#fff;background:none;border:0;cursor:pointer}
.sticky-call{display:none}
@media (max-width:760px){.sticky-call{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:40;gap:8px}
 .sticky-call a{flex:1;text-align:center;background:var(--or);color:#fff;font-weight:700;text-decoration:none;padding:13px;border-radius:999px;box-shadow:0 8px 24px rgba(0,0,0,.25)}
 .sticky-call a.d{background:var(--ink)} body{padding-bottom:70px}}
"""

JS = r"""
document.querySelectorAll('.dd>button').forEach(b=>b.addEventListener('click',e=>{const li=b.parentElement;const o=li.classList.toggle('open');b.setAttribute('aria-expanded',o)}));
const lb=document.getElementById('lb');
document.querySelectorAll('a.lb').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();lb.querySelector('img').src=a.href;lb.querySelector('p').textContent=a.dataset.cap||'';lb.classList.add('on')}));
lb.addEventListener('click',e=>{if(e.target.tagName!=='IMG')lb.classList.remove('on')});
document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.classList.remove('on')});
(function(){const H={1:[[465,720],[780,1050]],2:[[465,720],[780,1050]],3:[[465,720],[780,1050]],4:[[465,720],[780,1050]],5:[[465,720],[780,1020]],6:[[510,840]]};
const d=new Date(),m=d.getHours()*60+d.getMinutes(),r=H[d.getDay()]||[],open=r.some(x=>m>=x[0]&&m<x[1]);
document.querySelectorAll('[data-open]').forEach(el=>{el.textContent=open?'Ouvert maintenant':'Fermé actuellement';el.className=open?'open':'closed'});
document.querySelectorAll('.hours tr[data-d]').forEach(tr=>{if(tr.dataset.d.split(',').includes(String(d.getDay())))tr.classList.add('today')});})();
document.querySelectorAll('form.demo').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.querySelector('.ok').style.display='block'}));
"""

LOGO = img("359db57b72")

HEAD = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{B}img/w6d41a23f1a.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700;800&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{B}style.css">
<script defer src="https://stats.eliorpap.fr/script.js" data-website-id="c527fc52-5570-4611-a9e8-56e4c7506f9c"></script>
<script defer src="/suivi.js"></script>
</head>
<body>
<div class="demo-banner">Proposition de nouveau site pour Les Remorques du Moulin SA, réalisée par <a href="https://opteamize.ch">Opteamize</a>. Ceci est une démonstration, pas le site officiel.</div>
<div class="util"><div class="wrap"><span><span data-open>Horaires</span> · Lu–je 7h45–12h / 13h–17h30 · ve jusqu’à 17h · sa 8h30–14h</span><span><a href="{TEL_HREF}">{TEL}</a> · <a href="mailto:{MAIL}">{MAIL}</a></span></div></div>
<header class="site">
  <div class="wrap nav">
    <a class="brand" href="{B}" aria-label="Les Remorques du Moulin, accueil"><img src="{LOGO}" alt="Les Remorques du Moulin" width="155" height="46"></a>
    <button class="burger" aria-label="Menu" onclick="document.querySelector('.menu').classList.toggle('open')">☰</button>
    <ul class="menu">{nav}</ul>
    <a class="cta-tel" href="{TEL_HREF}">{TEL}</a>
  </div>
</header>
<main>
"""


def footer():
    rem = "".join(f'<a href="{B}{s}">{t}</a>' for t, s in REM[1:8])
    rem2 = "".join(f'<a href="{B}{s}">{t}</a>' for t, s in REM[8:])
    return f"""</main>
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><span class="logo"><img src="{LOGO}" alt="Les Remorques du Moulin"></span>
        <p>Les Remorques du Moulin SA<br>{ADR}</p>
        <a href="{TEL_HREF}">Tél. {TEL}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{MAPS}" target="_blank" rel="noopener">Itinéraire →</a><a href="{FB}" target="_blank" rel="noopener">Facebook</a></div>
      <div><b>Remorques</b>{rem}</div>
      <div><b>&nbsp;</b>{rem2}<a href="{B}occasions/">Occasions</a><a href="{B}actions/">Actions remorques</a></div>
      <div><b>Services</b><a href="{B}location/">Location</a><a href="{B}atelier/">Atelier et expertises</a><a href="{B}atelier/liquidations-pieces/">Liquidations pièces</a><a href="{B}conseils/">Conseils et FAQ</a><a href="{B}cgv/">Conditions générales</a><a href="{B}liens-amis/">Liens amis</a><a href="{B}contact/">Contact</a></div>
    </div>
    <div class="credit">Démo réalisée par <a href="https://opteamize.ch">Opteamize</a> · Textes, photos et tarifs repris de lesremorquesdumoulin.ch · Ceci n’est pas le site officiel.</div>
  </div>
</footer>
<div class="sticky-call"><a href="{TEL_HREF}">Appeler</a><a class="d" href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a></div>
<div id="lb" role="dialog" aria-modal="true"><button aria-label="Fermer">×</button><img alt=""><p></p></div>
<script>{JS}</script>
</body>
</html>
"""


PAGES = {}


def page(path, title, desc, body):
    PAGES[path] = (title, desc, body)


def phero(crumbs, title, sub="", bg="978328ea0b"):
    cr = " › ".join([f'<a href="{B}">Accueil</a>'] + [f'<a href="{B}{u}">{t}</a>' if u else t for t, u in crumbs])
    return f'<section class="phero" style="background-image:url({img(bg)})"><div class="wrap"><div class="crumbs">{cr}</div><h1>{title}</h1>{f"<p>{sub}</p>" if sub else ""}</div></section>'


DISCLAIMER = "* Les photos présentées sont fournies à titre illustratif. Les couleurs, dimensions ou détails peuvent varier légèrement par rapport au modèle exposé en raison des réglages d’écran, des évolutions de production ou des finitions personnalisées."
OFFRE = "Offre valable uniquement sur le véhicule du stock, sous réserve de vente intermédiaire, non cumulable avec d’autres offres."


def prod(p):
    specs = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p.get("specs", []))
    eq = p.get("eq", [])
    eqh = ""
    if eq:
        lis = "".join(f"<li>{x}</li>" for x in eq)
        eqh = f"<ul>{lis}</ul>" if len(eq) <= 5 else f"<details><summary>{p.get('eqt', 'Configuration')} ({len(eq)})</summary><ul>{lis}</ul></details>"
    opts = "".join(f"<li>{x}</li>" for x in p.get("opt", []))
    opth = f"<details><summary>{p.get('optt', 'Options possibles')}</summary><ul>{opts}</ul></details>" if opts else ""
    old = f"<s>{p['old']}</s><br>" if p.get("old") else ""
    prep = f"<small>{p['prep']}</small>" if p.get("prep") else ""
    pb = f'<div class="pricebox">{old}<div class="now">{p["price"]}</div>{prep}</div>'
    sold = p.get("sold")
    badge = f'<span class="badge">{"Vendu" if sold else p.get("badge", "")}</span>' if (sold or p.get("badge")) else ""
    brand = f'<span class="brandb">{p["brand"]}</span>' if p.get("brand") else ""
    subj = E(f"Demande : {p['name']}")
    act = "" if sold else f'<div class="act"><a class="p" href="{TEL_HREF}">Appeler</a><a href="mailto:{MAIL}?subject={subj}">Demander</a></div>'
    return f"""<article class="prod{' sold' if sold else ''}"><div class="pi"><img loading="lazy" src="{B}img/{p['img']}.webp" alt="{E(p['name'])}">{badge}{brand}</div>
<div class="pb"><h3>{p['name']}</h3>{f'<p class="sub">{p["sub"]}</p>' if p.get('sub') else ''}{f'<dl class="specs">{specs}</dl>' if specs else ''}{eqh}{opth}{pb}{act}</div></article>"""


def wt(kg_vide, cu, pt):
    return [("Poids à vide", kg_vide), ("Charge utile", cu), ("Poids total", pt)]


# ---------------------------------------------------------------- données retranscrites des affiches
SF = [
    dict(name="Ifor Williams HB 506", sub="Van à chevaux · démonstration à saisir", brand="Ifor Williams", img="sf-hb506", badge="Démo",
         specs=[("Transport", "Droit, 2 places"), ("1re immatriculation", "Août 2025")] + wt("~ 920 kg", "~ 1’680 kg", "2’600 kg"),
         eq=["Couleur disponible : graphite", "Plancher alu", "Sellerie", "Roue de secours avec housse", "Ancienne remorque de prêt (5 prêts seulement)", "Gros service effectué pour la vente", "Garantie 3 mois"], eqt="Détails",
         old="Prix neuf : env. 11’065 chf", price="8’900 chf"),
    dict(name="Böckmann Champion R", sub="Van à chevaux · toit rouge métallisé", brand="Böckmann", img="sf-champion-rouge", badge="−16 %",
         specs=[("Poids à vide", "903 kg"), ("Poids total", "2’400 kg")],
         eq=["Capitonnages", "Mousses sur les barres", "Châssis CFF-Plus", "Sellerie", "Rampe arrière", "Support de selle à l’extérieur", "Tête d’attelage verrouillable"], eqt="Équipements inclus",
         old="Prix normal : 11’599 chf", price="9’690 chf", prep="+ préparation et expertise : 150 chf"),
    dict(name="Plateau Böckmann", sub="HL-AL 4121/27 F", brand="Böckmann", img="sf-plateau-bockmann", badge="−12 %",
         specs=[("Chargement", "414 × 210 cm")] + wt("~ 668 kg", "~ 2’032 kg", "2’700 kg"),
         eq=["Ridelles en aluminium 35 cm", "Roue jockey automatique", "6 œillets d’arrimage sur rails coulissants"],
         old="Prix normal : 4’511 chf", price="3’950 chf", prep="+ préparation et expertise : 150 chf"),
    dict(name="Ifor Williams LM 125", sub="Plateau 2 essieux", brand="Ifor Williams", img="sf-lm125", badge="−20 %",
         specs=[("Chargement", "362 × 168 cm")] + wt("~ 695 kg", "~ 2’005 kg", "2’700 kg"),
         eq=["Ridelles en acier", "Casier à rampes", "Essieux à lames de ressort", "Tête d’attelage avec antivol"],
         old="Prix normal : 5’495 chf", price="4’395 chf", prep="+ préparation et expertise : 150 chf"),
    dict(name="Böckmann Traveller G2", sub="Occasion · transport diagonal 2 places", brand="Böckmann", img="sf-traveller-g2", sold=True,
         specs=[("1re mise en circulation", "Sept. 2024"), ("Poids à vide", "~ 1’295 kg"), ("Charge utile", "~ 1’405 kg"), ("Poids total", "2’700 kg")],
         old="Prix normal du marché : 19’900 chf", price="18’900 chf"),
    dict(name="Ifor Williams LM 105", sub="Plateau", brand="Ifor Williams", img="sf-lm105", sold=True,
         specs=[("Chargement", "301 × 168 cm")] + wt("~ 667 kg", "~ 2’833 kg", "3’500 kg"), old="Prix normal : 5’595 chf", price="4’790 chf"),
    dict(name="Böckmann Champion R", sub="Van à chevaux · toit bleu métallisé", brand="Böckmann", img="sf-champion-bleu", sold=True,
         specs=[("Poids à vide", "903 kg"), ("Poids total", "2’400 kg")], old="Prix normal : 11’963 chf", price="9’990 chf"),
    dict(name="Fourgon Böckmann", sub="Porte à deux vantaux", brand="Böckmann", img="sf-fourgon-bockmann", sold=True,
         specs=[("Chargement", "301 × 152 × 188 cm")] + wt("~ 595 kg", "~ 2’105 kg", "2’700 kg"), old="Prix normal : 5’295 chf", price="4’915 chf"),
]

TRANSPORT = "Transport usine–Ependes"
ACTIONS = [
    SF[1] | dict(sub="Van à chevaux · action fin de saison · toit rouge métallisé"),
    dict(name="RK-AL 2516/27", sub="Basculante arrière · action d’automne Böckmann", brand="Böckmann", img="lq-rkal2516", badge="−5 %",
         specs=[("Dim. intérieures", "256 × 165 × 30 cm"), ("Hors tout", "389 × 171 × 103 cm")] + wt("~ 750 kg", "~ 1’950 kg", "2’700 kg"),
         eq=["Plateau basculant arrière", "Ridelles en aluminium", "Casier à rampes", "4 boucles d’arrimage", "Plancher en acier", "Pompe électro-hydraulique sur batterie", "Pompe manuelle de secours", "Roue jockey automatique", TRANSPORT],
         opt=["Paire de béquilles : 215.- chf", "Paire de rampes : 705.- chf", "Réhausses pleines : <b>990.- chf</b> au lieu de 1’320.- (−25 %)", "Réhausses grillagées : <b>1’000.- chf</b> au lieu de 1’180.- (−15 %)"], optt="Options et action réhausses",
         old="Prix catalogue : 5’902.- chf", price="5’595.- chf", prep="Préparation et expertise : + 150.- chf"),
    dict(name="DK-AL 3218/27 P", sub="Tri-benne · action d’automne Böckmann", brand="Böckmann", img="lq-dkal3218", badge="−5 %",
         specs=[("Dim. intérieures", "324 × 180 × 35 cm"), ("Hors tout", "489 × 197 × 110 cm")] + wt("~ 930 kg", "~ 1’770 kg", "2’700 kg"),
         eq=["Plateau basculant tri-benne", "Ridelles en aluminium", "Casier à rampes", "Surbaissée, roue en R13", "4 boucles d’arrimage", "Plancher en acier", "Pompe électro-hydraulique", "Prise 13 pôles", TRANSPORT + " inclus"],
         opt=["Rampes + béquilles : + 920.- chf", "Réhausses pleines : <b>1’205.- chf</b> au lieu de 1’610.- (−25 %)", "Réhausses grillagées : <b>1’197.- chf</b> au lieu de 1’290.- (−10 %)"], optt="Options et action réhausses",
         old="Prix catalogue : 7’109.- chf", price="6’750.- chf", prep="Préparation et expertise : + 150.- chf"),
    dict(name="TPV EU2/3", sub="Bagagère sans frein, sans expertise périodique", brand="TPV", img="lq-eu23", badge="−14 %",
         specs=[("Dim. intérieures", "~ 202 × 123 × 70 cm"), ("Hors tout", "~ 296 × 168 × 121 cm")] + wt("~ 145 kg", "~ 605 kg", "750 kg"),
         eq=["Plateau fixe, ridelles en acier galvanisé de 35 cm et réhausses de ridelles de 35 cm", "Plancher en bois antidérapant", "4 œillets", "Prise 13 pôles"],
         opt=["Roue jockey + support : 57.- chf", "Filet de protection (220 × 150 cm) : 30.- chf", "Bâche plate bleue : 130.- chf"],
         price="1’385.- chf"),
    dict(name="TL-AL 2513/75 – 70", sub="Bâchée sans frein · offre 70e anniversaire Böckmann", brand="Böckmann", img="lq-tlal2513", badge="−20 %",
         specs=[("Dim. intérieures", "251 × 130 × 155 cm"), ("Hors tout", "363 × 176 × 205 cm")] + wt("173 kg", "577 kg", "750 kg"),
         eq=["Plateau fixe", "Bâche grise et arceaux", "Roue jockey + support", "Ridelles en aluminium", "4 œillets d’arrimage sur plancher", "Plancher en bois antidérapant", "Béquilles (paire)", "Prise 13 pôles", TRANSPORT + " (6,4 %)", "Sans frein et sans expertise périodique"],
         old="Prix catalogue : 1’910.- chf", price="1’510.- chf", prep="Préparation et expertise : + 90.- chf"),
    dict(name="KT-PB-AL 3015/27 M F – 70", sub="Fourgon pont-porte · offre 70e anniversaire Böckmann", brand="Böckmann", img="lq-ktpb3015", badge="−17 %",
         specs=[("Dim. intérieures", "325 × 151 × 209 cm"), ("Hors tout", "457 × 205 × 256 cm")] + wt("655 kg", "2’045 kg", "2’700 kg"),
         eq=["Fourgon avec parois latérales en aluminium", "Toit et nez en polyester gris ardoise", "Combinaison pont-porte", "6 œillets d’arrimage", "Plancher en bois antidérapant", "Roue jockey automatique", "Prise 13 pôles", TRANSPORT + " (6,4 %)"],
         old="Prix catalogue : 9’195.- chf", price="7’595.- chf", prep="Préparation et expertise : + 150.- chf"),
    dict(name="HL-AL 4121/27 F", sub="Plateau fixe", brand="Böckmann", img="lq-hlal4121", badge="−12 %",
         specs=[("Dim. intérieures", "414 × 210 × 35 cm"), ("Hors tout", "573 × 216 × 101 cm")] + wt("~ 668 kg", "~ 2’032 kg", "2’700 kg"),
         eq=["Plateau fixe", "Ridelles en aluminium", "6 œillets d’arrimage", "Roue jockey automatique", "Prise 13 pôles", TRANSPORT + " (5,9 %)"],
         old="Prix catalogue : 4’511.- chf", price="3’950.- chf", prep="Préparation et expertise : + 150.- chf"),
    dict(name="Master WCF – 70", sub="Van 2 places · offre 70e anniversaire Böckmann", brand="Böckmann", img="lq-master-wcf", badge="−10 %",
         specs=[("Dim. intérieures", "356 × 165 × 235 cm"), ("Hors tout", "471 × 220 × 277 cm")] + wt("1’084 kg", "1’316 kg", "2’400 kg"),
         eq=["Van 2 places", "Plancher aluminium", "Couleur beige métallisé (silk stone)", "Cache polyester sur renforts latéraux", "Pont arrière", "Ailes polyester", "Bat-flanc central capitonné", "Sellerie avec porte-selles", "Jantes alu Böckmann", "Prise 13 pôles", TRANSPORT + " (6,4 %)"],
         old="Prix catalogue : 15’400.- chf", price="13’770.- chf", prep="Préparation et expertise : + 150.- chf"),
    dict(name="Plateau LM 125", sub="2 essieux", brand="Ifor Williams", img="lq-lm125", badge="−18 %",
         specs=[("Plateau", "362 × 168 cm")] + wt("~ 695 kg", "~ 2’005 kg", "2’700 kg"),
         eq=["Plateau fixe", "Kit ridelles", "Pneus en 195/60 R12", "Tête d’attelage antivol", "Suspension à ressort à lames", "6 boucles d’ancrage"],
         opt=["Roue de secours : + 210.- chf", "Paire de rampes aluminium : + 700.- chf", "Paire de rampes acier : + 600.- chf", "Paire de béquilles : + 150.- chf"],
         old="Prix catalogue : 5’645.- chf", price="4’590.- chf", prep="Préparation et expertise : incluses"),
    dict(name="CT 136 HD", sub="Remorque porte-voiture", brand="Ifor Williams", img="lq-ct136", badge="−11 %",
         specs=[("Plateau", "400 × 186 × 37 cm")] + wt("~ 500 kg", "~ 2’100 kg", "2’600 kg"),
         eq=["Remorque porte-voiture avec rampes", "Feu LED", "Kit bloque-roue (inclus)", "Béquilles", "Pneus en 155/70 R12", "Tête d’attelage antivol", "Suspension à lames de ressort"],
         old="Prix catalogue : 4’400.- chf", price="3’890.- chf", prep="Préparation et expertise : offertes"),
    SF[6] | dict(sub="Van à chevaux · action fin de saison · toit bleu métallisé"),
]

OCC = [dict(name="Böckmann Traveller G3", sub="D’occasion · transport diagonal 3 places · 2018", brand="Böckmann", img="occ-traveller-g3", badge="Occasion",
            specs=[("Dim. intérieures", "458 × 200 × 240 cm"), ("Dim. extérieures", "570 × 254 × 281 cm"), ("Poids à vide", "~ 1’750 kg"), ("Charge utile", "~ 1’750 kg"), ("Poids total", "~ 3’500 kg"), ("1re mise en circulation", "Décembre 2018")],
            eq=["Révision complète : garnitures de freins et câbles de frein neufs, roulements neufs, amortisseurs d’essieux neufs", "Porte arrière", "Sellerie équipée", "Pare-bottes de protection", "Roue de secours", "Descente avant", "Châssis CFF-plus", "Ouverture estivale", "Caméra", "Mangeoires", "Barres d’attache", "Toit en polyester", "Côtés en aluminium", "Plancher aluminium"], eqt="Révision et équipements",
            old="Prix neuf : ~ 26’950 chf", price="15’900.- chf", prep="Expertisé du jour")]

# ---------------------------------------------------------------- location (texte de leur page)
def tarif4(j="90.-"):
    return [("1 jour", f"{j} chf"), ("2 jours", "170.- chf"), ("3 jours", "250.- chf"), ("1 semaine", "450.- chf")]


LOC = [
    ("Ifor Williams GX 105 HD", "Porte-engins", "w700cf1e182", [("Plateau", "~ 303 × 158 cm"), ("Hauteur de chargement", "~ 40 cm"), ("Rampes réglables", "180 cm")] + wt("~ 670 kg", "~ 2’830 kg", "3’500 kg"), tarif4()),
    ("Fourgon du Moulin", "Fourgon moto avec rampe d’accès et bloc de roues", "w0770638e1b", [("Dim. int.", "env. 300 × 150 × 168 cm")] + wt("~ 445 kg", "~ 855 kg", "1’300 kg"), tarif4()),
    ("Böckmann HL-AL 2516/15", "Remorque bâchée", "wf9408ac0c7", [("Dim. int.", "~ 256 × 165 × 160 cm")] + wt("~ 303 kg", "~ 1’197 kg", "1’500 kg"), [("1 jour", "80.- chf")]),
    ("Hapert Azure H-2", "Remorque bâchée", "wd149e79da6", [("Dim. int.", "~ 405 × 186 × 186 cm")] + wt("~ 793 kg", "~ 2’707 kg", "3’500 kg"), tarif4()),
    ("Böckmann Champion Esprit", "Van avec sellerie avant", "w4450dfcbda", [("Dim. int.", "~ 310 × 165 cm, haut. 230 cm"), ("Hauteur ext.", "273 cm")] + wt("~ 850 kg", "~ 1’550 kg", "2’400 kg"), tarif4()),
    ("Ifor Williams HB 506", "Van avec descente avant", "wae256c290a", [("Dim. int.", "~ 316 × 167 cm, haut. 226 cm"), ("Hauteur ext.", "275 cm")] + wt("~ 920 kg", "~ 1’680 kg", "2’600 kg"), tarif4()),
    ("Ifor Williams TB 4621", "Plateau semi-basculant", "w85265db8c1", [("Dim. int.", "~ 457 × 204 cm")] + wt("~ 800 kg", "~ 2’700 kg", "3’500 kg"), [("1 jour", "100.- à 150.- chf")]),
    ("WM Meyer frigorifique", "Remorque frigo", "w366173204b", [("Dim. int.", "~ 244 × 144 cm, haut. 180 cm")] + wt("~ 580 kg", "~ 720 kg", "1’300 kg"), tarif4("100.-")),
    ("Vezeko Motovan B08", "Remorque ouverte moto", "wbadf4bc768", [("Dim. int.", "~ 285 × 157 cm")] + wt("~ 350 kg", "~ 400 kg", "750 kg"), [("1 jour", "60.- chf")]),
]


def loc_card(n, t, im, specs, tarifs):
    sp = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in specs)
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in tarifs)
    return f"""<article class="prod"><div class="pi"><img loading="lazy" src="{B}img/{im}.webp" alt="{E(n)}"><span class="brandb">À louer</span></div>
<div class="pb"><h3>{n}</h3><p class="sub">{t}</p><dl class="specs">{sp}</dl><table class="tarifs">{tr}</table>
<div class="act"><a class="p" href="{TEL_HREF}">Réserver</a><a href="mailto:{MAIL}?subject={E('Location : ' + n)}">Par e-mail</a></div></div></article>"""


HOURS = f"""<table class="hours"><tr data-d="1,2,3,4"><td>Lundi – jeudi</td><td>7h45–12h00<br>13h00–17h30</td></tr><tr data-d="5"><td>Vendredi</td><td>7h45–12h00<br>13h00–17h00</td></tr><tr data-d="6"><td>Samedi</td><td>8h30–14h00 non-stop</td></tr><tr data-d="0"><td>Dimanche</td><td>Fermé</td></tr></table>"""

INFO = f"""<section class="block"><div class="wrap"><div class="info">
<div><h3>Nous trouver</h3><p><b>Les Remorques du Moulin SA</b><br>{ADR}</p><p>Nouveaux locaux à moins de 4 km de l’ancienne place.</p><p><a href="{MAPS}" target="_blank" rel="noopener">Itinéraire →</a></p></div>
<div><h3>Horaires d’ouverture</h3>{HOURS}</div>
<div><h3>Nous contacter</h3><p>Tél. <a href="{TEL_HREF}">{TEL}</a></p><p>Fax 024 435 17 43</p><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{B}contact/">Formulaire de contact →</a></p></div>
</div></div></section>"""

VIDEOS = f"""<section class="block alt"><div class="wrap"><h2 class="h2">L’atelier en vidéo</h2><p class="lead">Présentations en vidéo de certains travaux.</p><div class="vids">
<figure><video controls preload="metadata" src="https://video.wixstatic.com/video/e61787_1ccd2c7fe64f42dfae9953d4ce0bdb46/480p/mp4/file.mp4#t=1"></video><figcaption>Contrôle des freins</figcaption></figure>
<figure><video controls preload="metadata" src="https://video.wixstatic.com/video/e61787_4c7ef0e034134e8b9c4c0044f1957971/480p/mp4/file.mp4#t=1"></video><figcaption>Changement d’un toit</figcaption></figure>
<figure><video controls preload="metadata" src="https://video.wixstatic.com/video/e61787_3acdac7456914d68a6f213060f70421e/480p/mp4/file.mp4#t=1"></video><figcaption>Réparation d’un plancher</figcaption></figure>
</div></div></section>"""

# vignettes des catégories (photos tirées de chaque page)
CAT_IMG = {
    "remorques/vans-chevaux/": "fc479223ae", "remorques/bagageres/": "5e24880ce2", "remorques/plateaux/": "sf-plateau-bockmann",
    "remorques/basculantes/": "6e7e656e3f", "remorques/porte-voiture/": "f6b4d1c1e0", "remorques/transport-engins/": "63abe4b37d",
    "remorques/bateau/": "4337e37503", "remorques/fourgons/": "36bb535bde", "remorques/porte-moto/": "032f5354fc",
    "remorques/bachees/": "37c6e7f1a3", "remorques/betailleres/": "e900d36e36", "remorques/sur-mesure/": "349a3f801f",
}


def cats():
    return '<div class="cats">' + "".join(f'<a class="cat" href="{B}{s}"><img loading="lazy" src="{img(CAT_IMG[s])}" alt=""><span>{t}</span></a>' for t, s in REM[1:]) + "</div>"


# ================================================================= PAGES
# ---------------------------------------------------------------- ACCUEIL
page("", "Les Remorques du Moulin SA · Remorques, vans à chevaux, location · Ependes VD",
     "Vente, location, réparation et expertise de remorques jusqu’à 3,5 t à Ependes (VD) : vans à chevaux Böckmann et Ifor Williams, plateaux, bennes, porte-voitures, bateaux.",
     f"""<section class="hero" style="background-image:url({img('978328ea0b')})"><div class="wrap">
<span class="kick">Entreprise familiale · Ependes VD</span>
<h1>Le choix de la qualité</h1>
<p>Locations, réparations, ventes et expertises. Toutes remorques jusqu’à 3,5 t : vans à chevaux, plateaux, bennes, porte-voitures, bateaux.</p>
<div class="btns"><a class="btn" href="{B}remorques/">Voir nos remorques</a><a class="btn ghost" href="{B}location/">Louer une remorque</a><a class="btn ghost" href="{B}semaines-folles/">Les semaines folles</a></div>
</div></section>
<section class="facts"><div class="wrap">
<div><b>Jusqu’à 3,5 t</b><span>Toutes remorques</span></div>
<div><b>15 ans +</b><span>d’expérience en réparation et entretien</span></div>
<div><b>3 mécaniciens</b><span>Réparations, expertises, sur-mesure</span></div>
<div><b>Dès 60.- / jour</b><span>Location de remorques</span></div>
</div></section>

<section class="block"><div class="wrap">
<span class="tag">Les semaines folles</span>
<h2 class="h2">8 remorques sélectionnées passent en mode promo</h2>
<p class="lead">Vous cherchez un van à chevaux pour débuter la prochaine saison ? Vous avez besoin d’une remorque plateau pour vos loisirs ou votre entreprise ? C’est le moment de vous équiper à prix exceptionnel. Seulement 8 remorques, et pas une de plus.</p>
<div class="prods">{''.join(prod(p) for p in SF[:3])}</div>
<p style="margin-top:22px"><a class="btn dark" href="{B}semaines-folles/">Voir les 8 offres</a></p>
</div></section>

<section class="block alt"><div class="wrap">
<h2 class="h2">Nos remorques</h2>
<p class="lead">Un large choix de remorques en stock ou sur commande. Les véhicules peuvent être personnalisés à votre guise.</p>
{cats()}
<div class="btns" style="margin-top:22px"><a class="btn dark" href="{B}occasions/">Occasions</a><a class="btn line" href="{B}actions/">Actions remorques</a></div>
</div></section>

<section class="block"><div class="wrap split">
<div class="prose"><span class="tag">Qui sommes-nous</span><h2 class="h2">Venez visiter notre parc !</h2>
<p>Venez découvrir une entreprise familiale, père et fils, accompagnés de cinq employés qui feront tout leur possible pour vous guider au mieux dans l’achat ou la location de vans, de remorques bateaux, de remorques voitures et de remorques utilitaires.</p>
<p>Vous pourrez également bénéficier de précieux conseils, d’explications et d’un accompagnement personnalisé lors des services mécaniques et des expertises.</p>
<p>L’entreprise est équipée de tout nouveaux locaux fonctionnels, prêts à vous accueillir : garage, parc d’exposition, magasin, freinomètre.</p>
<div class="btns"><a class="btn" href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a><a class="btn line" href="{B}atelier/">L’atelier</a></div></div>
<div class="duo"><img loading="lazy" src="{img('fc479223ae')}" alt="Vans à chevaux sur le parc"><img loading="lazy" src="{img('4232883b58')}" alt="Le magasin de pièces"><img loading="lazy" src="{img('b05d3a7e03')}" alt="L’atelier"><img loading="lazy" src="{img('b09e364336')}" alt="Le parc d’exposition"></div>
</div></section>

<section class="block alt"><div class="wrap"><h2 class="h2">Nos services</h2><div class="svc">
<a href="{B}location/"><b>Location</b><p>Un imprévu, une urgence ? Pensez à la location : porte-engins, fourgons, bâchées, vans, frigo, moto.</p></a>
<a href="{B}atelier/"><b>Atelier et expertises</b><p>Préparation à l’expertise, service annuel, réparations et constructions sur mesure. Banc de freinage sur place.</p></a>
<a href="{B}contact/"><b>Contrôle avant achat</b><p>Vous achetez un véhicule à un particulier ? Contrôle complet en 23 points, en présence de l’acheteur et du vendeur.</p><p class="price">CHF 160.-</p></a>
<a href="{B}atelier/liquidations-pieces/"><b>Pièces et accessoires</b><p>Un grand stock de pièces détachées, de rampes et d’accessoires disponible au magasin.</p></a>
</div></div></section>

<section class="block"><div class="wrap">
<div class="news"><img loading="lazy" src="{img('c5e6570e03')}" alt="Remorque plateau Ifor Williams Towmax">
<div><span class="tag">Nouveauté</span><h2 class="h2" style="font-size:2rem">Arrivage de remorques plateau Ifor Williams Towmax</h2><p>Nous sommes ravis de vous annoncer l’arrivée en exclusivité de remorques Ifor Williams. Venez les découvrir !</p><a class="btn" href="{B}remorques/plateaux/">Les plateaux</a></div></div>
</div></section>

<section class="block alt"><div class="wrap"><h2 class="h2" style="text-align:center">Nos marques</h2><div class="brands">
<img loading="lazy" src="{img('7174a949a8')}" alt="Böckmann"><img loading="lazy" src="{img('67b4c27666')}" alt="Ifor Williams Trailers"><img loading="lazy" src="{img('8d7878f814')}" alt="TPV"><img loading="lazy" src="{img('d894cc0c91')}" alt="BW Trailers"><img loading="lazy" src="{img('4c6be05492')}" alt="Eduard">
</div><p class="fine" style="text-align:center">Tous les tarifs en ligne sont valables sur les véhicules en stock. Les prix des remorques sur commande peuvent changer à tout moment.</p></div></section>
{INFO}{VIDEOS}""")

# ---------------------------------------------------------------- SEMAINES FOLLES
page("semaines-folles/", "Les semaines folles · Les Remorques du Moulin", "8 remorques sélectionnées à prix action : vans à chevaux Ifor Williams et Böckmann, plateaux.",
     phero([("Les semaines folles", None)], "Les semaines folles", "8 remorques sélectionnées passent en mode promo ! Attention : seulement 8 remorques et pas une de plus.", "fc479223ae")
     + f"""<section class="block"><div class="wrap">
<p class="lead">Vous cherchez un van à chevaux pour débuter la prochaine saison ? Vous avez besoin d’une remorque plateau pour vos loisirs ou votre entreprise ? C’est LE moment de vous équiper de remorques haut de gamme à prix exceptionnel ! Venez nous rendre visite ou contactez-nous pour découvrir les offres.</p>
<h2 class="h2">Encore disponibles</h2><div class="prods">{''.join(prod(p) for p in SF if not p.get('sold'))}</div>
<h2 class="h2" style="margin-top:46px">Déjà vendues</h2><div class="prods">{''.join(prod(p) for p in SF if p.get('sold'))}</div>
<p class="fine">{OFFRE}</p></div></section>{INFO}""")

# ---------------------------------------------------------------- ACTIONS (liquidations remorques)
page("actions/", "Actions remorques · Les Remorques du Moulin", "Remorques en action : fin de saison, action d’automne Böckmann, offres 70e anniversaire Böckmann.",
     phero([("Remorques", "remorques/"), ("Actions", None)], "Bon plan : actions remorques", "Action fin de saison, action d’automne Böckmann sur les réhausses et offres spéciales 70e anniversaire Böckmann.", "86e66e387e")
     + f"""<section class="block"><div class="wrap"><div class="prods">{''.join(prod(p) for p in ACTIONS)}</div>
<p class="fine">Sous réserve de vente intermédiaire, valable uniquement sur le véhicule précité. Offre non cumulable avec d’autres conditions.<br>{DISCLAIMER}</p></div></section>{INFO}""")

# ---------------------------------------------------------------- OCCASIONS
page("occasions/", "Remorques d’occasion · Les Remorques du Moulin", "Remorques d’occasion et véhicules d’exposition, révisés et expertisés.",
     phero([("Remorques", "remorques/"), ("Occasions", None)], "Occasions", "Remorques d’occasion et véhicules d’exposition.", "fc479223ae")
     + f"""<section class="block"><div class="wrap"><p class="lead">N’hésitez pas à prendre contact avec nous ou à venir nous rendre visite directement, afin de voir de plus près l’occasion qui vous intéresse. Nous vous orienterons et vous conseillerons au mieux.</p>
<div class="prods">{''.join(prod(p) for p in OCC)}{prod(SF[0])}</div>
<p class="fine">{DISCLAIMER}</p></div></section>{INFO}""")

# ---------------------------------------------------------------- HUB REMORQUES
page("remorques/", "Nos remorques · Les Remorques du Moulin", "Vans à chevaux, bagagères, plateaux, bennes, porte-voitures, transport d’engins, bateaux, fourgons, bâchées, bétaillères et sur-mesure.",
     phero([("Nos remorques", None)], "Nos remorques", "Un large choix de remorques est disponible, en stock ou sur commande.", "b09e364336")
     + f"""<section class="block"><div class="wrap"><p class="lead">Notre site est mis à jour chaque semaine : vous y trouverez un large choix de remorques en stock ou sur commande. Les véhicules peuvent être personnalisés à votre guise. N’hésitez pas à nous contacter pour toute question supplémentaire !</p>
{cats()}
<div class="svc" style="margin-top:26px"><a href="{B}actions/"><b>Actions remorques</b><p>Fin de saison, action d’automne et offres 70e anniversaire Böckmann.</p></a><a href="{B}occasions/"><b>Occasions</b><p>Véhicules révisés, remis en état et garantis.</p></a><a href="{B}location/"><b>Un imprévu, une urgence ?</b><p>Pensez à la location !</p></a></div>
</div></section>{gallery('nos-remorques', 'Notre parc à Ependes')}{INFO}""")


def cat_page(slug, title, sub, page_key, body, bg, desc=None, gal_title="Galerie photos et fiches", skip=(), extra=""):
    page(slug, f"{title} · Les Remorques du Moulin", desc or sub,
         phero([("Nos remorques", "remorques/"), (title, None)], title, sub, bg)
         + f'<section class="block"><div class="wrap prose">{body}<p class="fine">{DISCLAIMER}</p></div></section>'
         + extra + gallery(page_key, gal_title, skip, sub="Cliquez sur une image pour l’agrandir.") + INFO)


def spec_cards(items):
    out = []
    for t, lines, pr in items:
        ls = "".join(f"<p>{x}</p>" for x in lines)
        out.append(f'<div class="spec"><h3>{t}</h3>{ls}{f"<p class=pr>{pr}</p>" if pr else ""}</div>')
    return '<div class="cards3">' + "".join(out) + "</div>"


SUR_DEMANDE = "Prix sur demande"

# ---------------------------------------------------------------- VANS
cat_page("remorques/vans-chevaux/", "Vans à chevaux Böckmann", "Remorques de transport de chevaux : toute la gamme Böckmann, en stock ou sur commande.", "nos-vans", """
<h3>Les différents châssis disponibles chez Böckmann</h3>
<p>Böckmann propose trois sortes de châssis selon la gamme du van choisi :</p>
<ul><li>Châssis surbaissé confort avec roue en 14 pouces</li><li>Châssis surbaissé avec amortisseurs individuels</li><li>Châssis standard (il est conseillé de mettre les amortisseurs en option)</li></ul>
<h3>Personnalisations disponibles</h3>
<p>Böckmann propose différents coloris pour ses véhicules. Vous avez vu un véhicule qui vous plaît sur le parc, mais la couleur ne correspond pas à votre recherche ? Nous pouvons vous commander un véhicule ! Prenez contact pour connaître le délai. Coloris disponibles sans supplément, coloris et décors disponibles avec supplément. Les modèles Esprit Black &amp; Silver ne sont pas concernés par ce choix de couleurs.</p>
<h3>Les gammes</h3>
<p>Toutes les gammes peuvent être commandées. N’hésitez pas à nous contacter afin de configurer le véhicule idéal pour votre utilisation.</p>
<ul>
<li><b>Gamme une place et demie</b> : 4 véhicules pour le transport d’un cheval, ou d’un cheval et d’un poulain : Uno Esprit Silver &amp; Black, Uno, Uno Champion Silver &amp; Black, Champion Uno.</li>
<li><b>Gamme Duo</b> : deux places, panneaux de côté en bois. Une gamme de vans bon marché avec des parois en panneaux Plywood.</li>
<li><b>Gamme Champion</b> : côtés en aluminium. Des parois en panneaux aluminium qui assurent une longévité à toute épreuve.</li>
<li><b>Gamme Comfort / Master</b> : coque polyester. Des parois en panneaux polyester qui assurent une longévité à toute épreuve.</li>
<li><b>Gamme Big Master / Big Champion R / Big Portax</b> et <b>gamme Portax</b> (nouveau design 2023) : des vans plus spacieux pour un confort d’utilisation important.</li>
<li><b>Gamme grand modèle</b> et <b>gamme spéciale avec porte-calèche</b>.</li>
<li><b>Gamme Traveller</b> : transport des chevaux en diagonale.</li>
</ul>
<p><a class="btn" href="/remorques-du-moulin/conseils/choisir-son-van/">Quel van pour quel usage ?</a></p>""", "fc479223ae", gal_title="Nos vans en stock, sur commande et les gammes Böckmann")

# ---------------------------------------------------------------- BAGAGÈRES
cat_page("remorques/bagageres/", "Remorques bagagères sans frein", "Un grand choix de remorques légères non freinées, max. 750 kg. Sans expertise périodique !", "copie-de-remorque-non-freinée-2", """
<p>Nous vous proposons en stock un grand choix de remorques légères non freinées, d’un poids maximum de 750 kg, <b>sans expertise périodique</b>.</p>
<ul><li>Remorques avec roues en dessous</li><li>Remorques TPV, gammes EU0 / EU1 / EU2</li><li>Remorques Böckmann, gamme TL-AL</li><li>Remorques avec rampe arrière Ifor Williams</li></ul>
<p>D’autres tailles et poids sont disponibles sur commande chez tous les fournisseurs. Options de personnalisation possibles, suivant le stock disponible.</p>""", "5e24880ce2")

# ---------------------------------------------------------------- PLATEAUX
cat_page("remorques/plateaux/", "Remorques plateau freinées", "Un grand choix de remorques plateaux, connues pour leur fiabilité.", "remorque-pont", """
<p>Nous vous proposons un grand choix de remorques plateaux, connues pour leur fiabilité. Il ne vous reste plus qu’à venir visiter notre parc : nous serons ravis de répondre à toutes vos questions.</p>
<p>Toutes les remorques présentées sont des exemples ; vous avez la possibilité de les personnaliser sur commande. Une multitude de tailles est disponible chez tous les fournisseurs.</p>
<ul><li>Gamme 1’000 kg à 1’500 kg</li><li>Gamme 2’000 kg</li><li>Gamme 2’700 kg</li><li>Gamme 3’500 kg</li></ul>""", "sf-plateau-bockmann")

# ---------------------------------------------------------------- BASCULANTES
cat_page("remorques/basculantes/", "Remorques basculantes – bennes", "Un grand choix de remorques bennes : électriques ou non, un, deux ou trois essieux.", "rem-basculante-benne", """
<ul><li>Électriques ou non</li><li>Un, deux ou trois essieux</li><li>Basculement arrière ou trois côtés</li><li>Acier ou aluminium</li></ul>
<p>Remorques basculantes manuelles, manuelles et électriques, et basculantes Ifor Williams à basculement arrière électrique : Ifor Williams propose des basculantes robustes, polyvalentes et fiables pour tous vos travaux.</p>""", "6e7e656e3f",
         extra=f"""<section class="block alt"><div class="wrap"><h2 class="h2">Sur commande</h2>{spec_cards([("Ifor Williams TT2515", ["Avec réhausses pleines", "Dimensions : 246 × 149 cm", "Poids à vide : ~ 730 kg", "Charge utile : ~ 1’970 kg", "Poids total : 2’700 kg", "Basculante arrière, plateau en profilé alu, roue de secours, réhausses pleines, casier à rampes et kit protection de feu inclus. Pompe électro-hydraulique, pompe manuelle d’urgence, roues en 165 R13C, suspension à lames de ressort.", "Options : rampes aluminium ou acier, anneau DIN 40, béquilles."], SUR_DEMANDE + " · préparation et expertise incluses")])}</div></section>""")

# ---------------------------------------------------------------- PORTE-VOITURE
cat_page("remorques/porte-voiture/", "Remorques porte-voitures", "Une large gamme de remorques porte-voiture pour tous les budgets.", "porte-voiture", """
<p>Nous développons une large gamme de remorques porte-voiture pour tous les budgets ! N’hésitez pas à nous contacter pour plus de renseignements.</p>""", "f6b4d1c1e0",
         extra=f"""<section class="block alt"><div class="wrap"><h2 class="h2">Sur commande</h2>{spec_cards([("TPV un essieu HL-EBK 3520/18", ["Dimensions : 350 × 200 cm", "Poids à vide : ~ 475 kg", "Charge utile : ~ 1’325 kg", "Poids total : 1’800 kg", "Plateau inclinable mécaniquement, rampes de chargement, roue jockey automatique, treuil, bloque-roue."], SUR_DEMANDE + " · préparation et expertise incluses")])}</div></section>""")

# ---------------------------------------------------------------- TRANSPORT D'ENGINS
cat_page("remorques/transport-engins/", "Remorques transport d’engins", "Pour le transport d’engins, nous préconisons la marque Ifor Williams.", "transport-d-engins", "", "63abe4b37d",
         extra=f"""<section class="block alt"><div class="wrap"><h2 class="h2">Les gammes Ifor Williams</h2>{spec_cards([
             ("Gamme GH", ["La plus jeune des porte-engins d’Ifor Williams, disponible uniquement en rampes individuelles. Construction soudée et galvanisée, charges utiles parmi les meilleures de toutes les remorques Ifor Williams.", "De série : garde-boue plats en acier larmé, 5 paires d’anneaux d’arrimage, pan arrière coupé pour une faible pente de chargement, rampes individuelles de 145 cm, essieux à lames paraboliques, repose-godet, tête d’attelage avec antivol intégré."], ""),
             ("Gamme GX", ["Construite à partir de sections d’acier pliées pré-galvanisées, avec des côtés pleins pour une plus grande polyvalence.", "De série : garde-boue accessibles, 4 rampes différentes possibles (selon disponibilités), essieux à lames paraboliques, repose-godet, tête d’attelage avec antivol intégré."], ""),
             ("Gamme GP", ["Largement reconnue dans la profession comme la plus robuste des porte-engins. Cadre ouvert en acier rectangulaire, intégré au châssis.", "De série : garde-boue accessibles, essieux à lames paraboliques, repose-godet, tête d’attelage avec antivol intégré, ridelles ouvertes (ou fermées en option)."], ""),
             ("Gamme TB", ["Plateau semi-basculant, spécifiquement conçu pour le transport d’engins de chantier et de voitures. Ultra-polyvalente, elle peut aussi transporter du matériel grâce à l’option des ridelles.", "De série : casier à rampes et paire de rampes d’environ 100 cm, plancher en bois avec rebords en acier, pompe hydraulique manuelle à simple effet, tête d’attelage avec antivol intégré, essieux à lames de ressort haute performance."], "")])}</div></section>""")

# ---------------------------------------------------------------- BATEAU
cat_page("remorques/bateau/", "Remorques à bateaux", "Les remorques TPV de Böckmann : un choix important pour le transport de bateaux.", "remorque-bateau", """
<p>Les remorques TPV de Böckmann offrent un choix important dans les remorques de transport de bateaux. Elles sont reconnues pour leur fiabilité, leur prix compétitif et la qualité de la grande marque allemande. Il ne vous reste qu’à venir visiter le stock important des Remorques du Moulin : vous serez convaincus.</p>
<ul><li>Remorque à bateau sans freins (sans expertise périodique)</li><li>Remorque à bateau avec freins, un essieu</li><li>Remorque à bateau avec freins, deux essieux</li></ul>
<p>Besoin d’un transport de bateau avec chauffeur ? Voir <a href="/remorques-du-moulin/location/#bateau">notre partenaire</a>.</p>""", "4337e37503")

# ---------------------------------------------------------------- FOURGONS
cat_page("remorques/fourgons/", "Remorques fermées et fourgons", "Un grand choix de remorques fermées, fourgons et caissons.", "remorque-fermée-fourgon", """
<p>Un grand choix de remorques fermées, de fourgons et de caissons s’offre à vous, en stock ou sur commande.</p>""", "36bb535bde",
         extra=f"""<section class="block alt"><div class="wrap"><h2 class="h2">Sur commande</h2>{spec_cards([("BW Trailer fourgon", ["Dim. int. : 250 × 150 × 150 cm", "Poids à vide : ~ 405 kg", "Charge utile : ~ 345 kg", "Poids total : 750 kg", "2 essieux non freinés avec roues extérieures, 2 portes arrière, roue jockey, éclairage encastré, hayon latéral."], SUR_DEMANDE)])}</div></section>""")

# ---------------------------------------------------------------- PORTE-MOTO
cat_page("remorques/porte-moto/", "Remorques porte-moto", "Un large choix de porte-moto : nous vous présenterons LA remorque idéale.", "copie-de-remorque-non-freinée-1", """
<p>Les Remorques du Moulin vous proposent un large choix de porte-moto. En fonction de vos besoins, nous vous présenterons LA remorque idéale. Personnalisables, elles conviennent aux motos routières, sportives, tout-terrain…</p>""", "032f5354fc",
         extra=f"""<section class="block alt"><div class="wrap"><h2 class="h2">Modèles</h2>{spec_cards([
             ("Remorque ouverte Eduard avec rampes", ["Sur commande", "Dimensions : ~ 311 × 180 cm", "Poids à vide : ~ 435 kg · charge utile : ~ 915 kg · poids total : 1’350 kg", "Véhicule freiné"], "2’765 chf TTC · + préparation et expertise 150 chf"),
             ("Remorque ouverte Ifor Williams", ["Dimensions : ~ 221 × 121 cm", "Poids à vide : ~ 248 kg · charge utile : ~ 502 kg · poids total : 750 kg", "Véhicule non freiné"], "1’890 chf TTC · + préparation et expertise 90 chf"),
             ("Remorque fermée – fourgon", ["Dimensions : ~ 300 × 150 × 158 cm", "Poids à vide : ~ 420 kg · charge utile : ~ 930 kg · poids total : 1’350 kg", "Véhicule freiné (prix sans la porte de visite)"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
             ("Remorque fermée – fourgon aluminium", ["Dimensions : ~ 250 × 130 × 176 cm", "Poids à vide : ~ 438 kg · charge utile : ~ 912 kg · poids total : 1’350 kg", "Véhicule freiné (prix sans la porte de visite)"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
             ("Remorque fermée – fourgon 2’000 kg", ["Dimensions : ~ 300 × 150 × 180 cm", "Poids à vide : ~ 780 kg · charge utile : ~ 1’920 kg · poids total : 2’000 kg", "Véhicule freiné"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
             ("Remorque fermée – fourgon aluminium 2’700 kg", ["Dimensions : ~ 300 × 180 × 209 cm", "Poids à vide : ~ 780 kg · charge utile : ~ 1’920 kg · poids total : 2’700 kg", "Véhicule freiné (prix sans la porte de visite ni la roue de secours)"], SUR_DEMANDE + " · + préparation et expertise 150 chf")])}</div></section>""")

# ---------------------------------------------------------------- BÂCHÉES
BACHE = [
    ("Un essieu · 750 kg", ["Dim. int. : 170 × 107 × 115 cm", "Sans frein = sans expertise périodique !"], "Acier : 1’300 chf TTC · alu strié : 1’530 chf TTC · préparation et expertise (90 chf) offertes"),
    ("Un essieu · 750 kg", ["Dim. int. : 202 × 107 × 115 cm", "Sans frein = sans expertise périodique !"], "Acier : 1’440 chf TTC · alu strié : 1’600 chf TTC · préparation et expertise (90 chf) offertes"),
    ("Un essieu · 750 kg · aluminium", ["Dim. int. : 202 × 107 × 115 cm", "Sans frein = sans expertise périodique !"], SUR_DEMANDE + " · préparation et expertise (90 chf) offertes"),
    ("Un essieu · 750 kg · alu premium", ["Dim. int. : 210 × 130 × 155 cm", "Sans frein = sans expertise périodique !", "Possible aussi en remorque freinée un essieu"], SUR_DEMANDE + " · + préparation et expertise 90 chf"),
    ("Un essieu · 750 kg · alu premium", ["Dim. int. : 250 × 130 × 155 cm", "Sans frein = sans expertise périodique !"], SUR_DEMANDE + " · + préparation et expertise 90 chf"),
    ("Un essieu · 1’350 kg · alu premium", ["Dim. int. : 250 × 130 × 155 cm"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Un essieu · 750 kg", ["Dim. int. : 256 × 140 × 130 cm"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Un essieu · 1’500 kg", ["Dim. int. : 256 × 160 × 160 cm"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Deux essieux · 2’000 kg", ["Dim. int. : 305 × 150 × 175 cm"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Deux essieux · 2’000 kg", ["Dim. int. : 256 × 165 × 160 cm"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Deux essieux · 2’700 kg", ["Dim. int. : 306 × 165 × 180 cm", "Disponible également en 2’000 kg"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Deux essieux · 2’700 kg", ["Dim. int. : 324 × 180 × 185 cm", "Disponible également en 2’000, 3’000 et 3’500 kg"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Deux essieux · 3’000 kg", ["Dim. int. : 374 × 180 × 205 cm", "Disponible également en 2’000, 2’700 et 3’500 kg"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
    ("Deux essieux · 3’500 kg", ["Dim. int. : 414 × 210 × 215 cm", "Disponible également en 3’000 kg"], SUR_DEMANDE + " · + préparation et expertise 150 chf"),
]
cat_page("remorques/bachees/", "Remorques bâchées", "Découvrez les possibilités de remorques avec bâche, personnalisables de A à Z.", "remorque-bâchée", """
<p>Un très grand choix de remorques s’offre à vous ! N’hésitez pas à nous demander conseil. Vous pouvez personnaliser :</p>
<ul><li>la longueur de la remorque de base (de 170 à 605 cm !)</li><li>la largeur de la remorque de base (de 110 à 250 cm !)</li><li>la hauteur de la bâche</li><li>la capacité de charge de la remorque : de 750 kg à 3’500 kg</li><li>les possibilités d’ouverture de la bâche</li><li>la couleur de la bâche (avec ou sans supplément selon le fournisseur)</li><li>mais aussi… l’impression du logo de votre entreprise, par exemple !</li></ul>
<p>Böckmann propose des systèmes de bâche avec couleur au choix sur toutes ses remorques plateaux, freinées ou non. Configurez votre remorque sur le site Böckmann et demandez-nous un devis : tarif sur demande.</p>""", "37c6e7f1a3",
         extra=f"""<section class="block alt"><div class="wrap"><h2 class="h2">Exemples de remorques bâchées</h2>{spec_cards(BACHE)}</div></section>""")

# ---------------------------------------------------------------- BÉTAILLÈRES
cat_page("remorques/betailleres/", "Bétaillères Ifor Williams", "Les bétaillères disponibles sur commande. Réservez la vôtre !", "copie-de-gamme-en-aluminium-böckman-1", """
<p>Les bétaillères Ifor Williams sont disponibles sur commande, en attente de livraison. <b>Réservation possible : réservez la vôtre !</b></p>""", "e900d36e36")

# ---------------------------------------------------------------- SUR MESURE
cat_page("remorques/sur-mesure/", "Remorques sur mesure", "Dans nos ateliers, nous concrétisons tous vos projets de remorques originales.", "remorque-sur-mesure", """
<p>Dans nos ateliers, nous concrétisons tous vos projets de remorques originales : aménagement de living, frigo, remorque pour la vente, etc.</p>
<p>Vous ne trouvez pas ce qui vous convient dans le commerce ? Notre équipe vous propose de personnaliser votre remorque pour satisfaire vos exigences.</p>
<p><a class="btn" href="/remorques-du-moulin/contact/">Parlez-nous de votre projet</a></p>""", "349a3f801f", gal_title="Quelques réalisations")

# ---------------------------------------------------------------- LOCATION
page("location/", "Location de remorques · Les Remorques du Moulin", "Location de porte-engins, fourgons, bâchées, vans à chevaux, plateau semi-basculant, remorque frigo et moto à Ependes, dès 60.- par jour.",
     phero([("Location", None)], "Location de remorques", "Un imprévu, une urgence ? Pensez à la location ! Porte-engins, fourgons, bâchées, vans, frigo et moto, dès 60.- par jour.", "86e66e387e")
     + f"""<section class="block"><div class="wrap"><div class="rent">{''.join(loc_card(*l) for l in LOC)}</div></div></section>
<section class="block alt"><div class="wrap"><h2 class="h2">Conditions de location</h2>
<p class="lead">Ne pas oublier les limitations de vitesse et la charge utile de votre véhicule tracteur et de la remorque !</p>
<div class="rules">
<div><b>Permis</b>Contrôlez sur votre permis de conduire que vous avez le permis « remorque ». Nous faisons une copie de votre permis de conduire ainsi que du permis du véhicule tracteur suisse.</div>
<div><b>Attelage</b>Contrôlez que votre crochet d’attelage est bien expertisé.</div>
<div><b>Caution</b>Nous demandons une caution de Fr. 200.-</div>
<div><b>Retrait et retour</b>Les véhicules loués doivent être cherchés et ramenés dans les horaires d’ouverture, du lundi au vendredi, de 8h à 12h et de 13h à 17h.</div>
<div><b>Propreté</b>Les véhicules partent propres et reviennent propres. Un montant de Fr. 85.- par heure sera retenu s’ils reviennent sales.</div>
<div><b>Retard</b>Si vous dépassez le temps de retour, prévenez-nous au <a href="{TEL_HREF}">{TEL}</a> : il se peut que demain, ce soit vous qui ayez loué cette remorque !</div>
<div><b>État</b>Vous constatez au départ que le véhicule est propre et en bon état.</div>
<div><b>Assurance</b>Nos véhicules sont assurés en casco complète. Une franchise de Fr. 500.- vous sera demandée en cas d’accident.</div>
</div></div></section>
<section class="block" id="bateau"><div class="wrap split"><div class="prose"><span class="tag">Partenaire</span><h2 class="h2">Transport de bateau avec chauffeur</h2>
<p><b>MB-Composite</b><br>Mathias Bavaud, 1400 Yverdon-les-Bains</p><p><a href="tel:+41244461350">024 446 13 50</a><br><a href="mailto:mathias@mb-travaux-composite.ch">mathias@mb-travaux-composite.ch</a></p></div>
<div class="ph"><img loading="lazy" src="{img('fa6dcf51ae')}" alt="Transport de bateau"></div></div></section>{INFO}""")

# ---------------------------------------------------------------- ATELIER
page("atelier/", "Atelier, réparations et expertises · Les Remorques du Moulin", "Préparation à l’expertise, service annuel, réparations, constructions sur mesure, pièces détachées et accessoires.",
     phero([("Atelier", None)], "Services de réparation", "Trois mécaniciens à votre service pour toutes réparations, préparations à l’expertise ou constructions sur mesure.", "b05d3a7e03")
     + f"""<section class="block"><div class="wrap split"><div class="prose">
<h2 class="h2">Préparation à l’expertise et service annuel</h2>
<p>Venez profiter de notre expérience de plus de 15 ans dans la réparation et l’entretien des remorques. Nous mettons tout en œuvre pour vous proposer un service optimal et de qualité.</p>
<p>L’équipe dispose d’outillages spécifiquement conçus pour la réparation de remorques, dont un freinomètre (test de freinage), et de connaissances propres aux remorques.</p>
<h3>Réparations et constructions</h3>
<p>Vous ne trouvez pas ce qui vous convient dans le commerce ? Notre équipe vous propose de personnaliser votre remorque pour satisfaire vos exigences.</p>
<h3>Contrôle avant achat entre particuliers</h3>
<p>Vous achetez un véhicule à un particulier ? Nous sommes là pour vous aider. Nous proposons pour <b>CHF 160.-</b> un contrôle complet du véhicule :</p>
<ul><li>en présence de l’acheteur et du vendeur, pour respecter une position neutre de notre part ;</li><li>23 points de contrôle ;</li><li>passage au banc de freinage, comme à l’expertise ;</li><li>sécurité assurée. Acheteur : évitez les mauvaises surprises ! Vendeur : vendez sereinement !</li></ul>
<div class="btns"><a class="btn" href="{TEL_HREF}">Prendre rendez-vous</a></div></div>
<div class="duo"><img loading="lazy" src="{img('b05d3a7e03')}" alt="Atelier"><img loading="lazy" src="{img('df8a82847e')}" alt="Atelier"><img loading="lazy" src="{img('4232883b58')}" alt="Magasin de pièces"><img loading="lazy" src="{img('21cdbe71cc')}" alt="Van en réparation"></div>
</div></section>
<section class="block alt"><div class="wrap"><h2 class="h2">Pièces détachées et accessoires</h2>
<div class="svc">
<div class="s"><b>Pièces détachées</b><p>Un grand stock est disponible en magasin. Pour toute commande, nous avons besoin du modèle des pièces ou de photos pour répondre au mieux à votre demande.</p></div>
<a href="{B}atelier/rampes/"><b>Rampes</b><p>Un grand stock de rampes : choisissez-les et emportez-les directement !</p></a>
<div class="s"><b>Accessoires</b><p>Caméras de surveillance pour vans, roues jockey, pieds télescopiques, rampes de chargement pour voitures, machines de chantier ou motos, réhausses en treillis, fenêtres, antivols, selleries intérieures ou extérieures, etc.</p></div>
<div class="s"><b>Miroir d’attelage</b><p>Un miroir posé sur votre van qui vise l’attelage : très pratique, peu onéreux, il évite bien des problèmes.</p><p class="price">CHF 150.- montage compris</p></div>
</div></div></section>
<section class="block"><div class="wrap split rev"><div class="ph" style="background:#000"><img loading="lazy" src="{img('0abd4c3601')}" alt="Chargeur de batterie" style="object-fit:contain"></div>
<div class="prose"><span class="tag">Nouveau</span><h2 class="h2">Chargeur et maintien de charge</h2>
<ul><li>Mode Recovery pour les batteries complètement déchargées</li><li>Charge 8 courbes entièrement automatique</li><li>Commutation automatique vers la conservation de charge</li><li>Écran LED animé, instructions en allemand, anglais et français</li><li>Témoin du niveau de charge de la batterie en pourcentage</li><li>Boîtier robuste avec protège-arêtes, bornes isolées de qualité, crochet de montage</li><li>Protection contre les inversions de polarité, les surtensions, les étincelles et les courts-circuits</li></ul>
<table class="tarifs" style="max-width:340px"><tr><td>6 A</td><td>127 chf / pce</td></tr><tr><td>10 A</td><td>157 chf / pce</td></tr></table></div></div></section>
{gallery('atelier', 'L’atelier en images', skip=('0abd4c3601',))}{VIDEOS}{INFO}""")

page("atelier/liquidations-pieces/", "Liquidations pièces · Les Remorques du Moulin", "Pièces et accessoires en liquidation : roulettes de roue jockey, rampes acier.",
     phero([("Atelier", "atelier/"), ("Liquidations pièces", None)], "Liquidations pièces", "Pièces et accessoires à prix cassés, dans la limite du stock.", "4232883b58")
     + f"""<section class="block"><div class="wrap"><div class="prods">
<article class="prod"><div class="pi"><img loading="lazy" src="{img('dba049f567')}" alt="Roulette de roue jockey"><span class="badge">−50 %</span></div><div class="pb"><h3>Roulette de roue jockey</h3><dl class="specs"><div><dt>Diamètre roue</dt><dd>22 cm</dd></div><div><dt>Largeur roue</dt><dd>7 cm</dd></div><div><dt>Diamètre de l’axe</dt><dd>20 mm</dd></div><div><dt>Longueur de l’axe</dt><dd>5,5 cm</dd></div></dl><div class="pricebox"><s>58.- TTC</s><div class="now">28.- chf</div></div></div></article>
<article class="prod"><div class="pi"><img loading="lazy" src="{img('72141091aa')}" alt="Rampes acier"></div><div class="pb"><h3>Rampes acier</h3><dl class="specs"><div><dt>Longueur</dt><dd>122 cm</dd></div><div><dt>Largeur</dt><dd>10,5 cm</dd></div></dl><p>Possibilité de visser les rampes ensemble (exemple : 5 rampes vissées ensemble pour charger un transpalette : 125.- chf).</p><div class="pricebox"><div class="now">25.- chf / pce</div></div></div></article>
</div></div></section>{gallery('destockage', 'Photos', skip=('dba049f567', '72141091aa'))}{INFO}""")

page("atelier/plaques-aluminium/", "Plaques d’aluminium · Les Remorques du Moulin", "Planches en aluminium emboîtables pour planchers de remorques, coupe sur place.",
     phero([("Atelier", "atelier/"), ("Plaques d’aluminium", None)], "Plaques d’aluminium", "Des planches en aluminium emboîtables, coupées sur place dans notre atelier.", "5e4df135a1")
     + f"""<section class="block"><div class="wrap split"><div class="prose">
<dl class="specs" style="max-width:520px"><div><dt>Longueur</dt><dd>6,20 m</dd></div><div><dt>Largeur</dt><dd>20 cm</dd></div><div><dt>Épaisseur</dt><dd>1,8 cm</dd></div><div><dt>Poids d’une planche</dt><dd>~ 19,5 kg</dd></div></dl>
<p>Les planches s’emboîtent les unes dans les autres. Vente uniquement à la planche. Nous pouvons les couper sur place dans notre atelier.</p>
<table class="tarifs" style="max-width:420px"><tr><td>Planche</td><td>175.- chf TTC</td></tr><tr><td>Soit au m²</td><td>141.15 chf</td></tr><tr><td>Coupe</td><td>6.- chf / coupe</td></tr></table></div>
<div class="ph"><img loading="lazy" src="{img('5e4df135a1')}" alt="Plaques d’aluminium"></div></div></section>
{gallery('planchesaluminium', 'Changement de plancher sur un van Fautras et sur une remorque bagagère', skip=('5e4df135a1',))}{INFO}""")

page("atelier/rampes/", "Rampes · Les Remorques du Moulin", "Large choix de rampes en stock, de 250 à 300 cm, charge utile de ~315 kg à 6’000 kg, rampes à fumier.",
     phero([("Atelier", "atelier/"), ("Rampes", None)], "Rampes en stock", "De 250 à 300 cm de long, avec une charge utile de ~315 kg à 6’000 kg. Rampes à fumier de 300 à 500 cm.", "ba3102c555")
     + f"""<section class="block"><div class="wrap"><p class="lead">Venez découvrir un large choix de rampes, avec ou sans rebords. Nous avons également des rampes à fumier de 300 à 500 cm de long. Le tableau récapitulatif des rampes en stock et de nos tarifs se trouve dans la galerie ci-dessous.</p>
{spec_cards([("Rampe pliable · nouvel arrivage", ["Rampe pleine en aluminium, pliable", "Supporte au maximum 340 kg par pièce", "Idéale pour tracteur à gazon, moto…", "Pliée : 115 × 28 × 14 cm · dépliée : 220 × 28 cm"], SUR_DEMANDE),
             ("Rampes acier 122 × 10,5 cm", ["Possibilité de visser les rampes ensemble", "Exemple : 5 rampes vissées pour charger un transpalette : 125.- chf"], "25.- chf / pce"),
             ("Rampes acier 122 × 34 cm", ["Possibilité de visser les rampes ensemble"], "39.- chf / pce")])}
</div></section>{gallery('rampes', 'Nos rampes et le tableau des tarifs')}{INFO}""")

# ---------------------------------------------------------------- CONSEILS
FAQ = f"""
<details open><summary>Quel poids sur la boule d’attelage ?</summary><p>Mettre du poids sur l’attelage sécurise la conduite et évite des accidents trop fréquents avec des remorques. Selon votre véhicule tracteur et votre remorque, demandez-nous quel devrait être le poids idéal sur votre boule d’attelage. En général, on conseille 50 kg.</p>
<div style="position:relative;aspect-ratio:16/9;max-width:720px"><iframe src="https://www.youtube-nocookie.com/embed/DnLQ7nHY79U" title="Le poids sur l’attelage" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:12px" allowfullscreen></iframe></div></details>
<details><summary>Cours de conduite avec une remorque à chevaux</summary><p>Nous avons mis en place un partenariat avec la section vaudoise du TCS, qui propose des cours de conduite avec des remorques. Beaucoup de clientes et clients qui viennent d’acheter une remorque ou un van appréhendent de le conduire : avec une remorque achetée aux Remorques du Moulin, vous bénéficiez d’une réduction de CHF 50.-</p><p><a href="https://www.tcs.ch/fr/le-tcs/sections/vaud/content/cours/" target="_blank" rel="noopener">Informations sur les cours du TCS Vaud →</a></p></details>
<details><summary>Quel permis pour tracter une remorque ?</summary><p>Un permis est obligatoire si le poids total de l’ensemble dépasse 3,5 t, ou si le poids de la remorque est supérieur à 750 kg et au poids à vide du véhicule tracteur.</p><p>Pour toute information ou un rendez-vous pour faire le permis : M. Besancet, <a href="tel:+41797201000">079 720 10 00</a>, à Ependes VD.</p><p><a href="http://www.lepermisdeconduire.ch" target="_blank" rel="noopener">lepermisdeconduire.ch</a> · <a href="http://www.fuehrerausweise.ch/?lang=fr" target="_blank" rel="noopener">fuehrerausweise.ch</a></p></details>
<details><summary>Assurance RC et casco avec une remorque</summary><p>Il n’est pas nécessaire de faire une assurance RC pour votre remorque : celle du véhicule tracteur couvre en général le véhicule tracté.</p><p>Par contre, l’assurance casco partielle ou intégrale du véhicule tracteur ne couvre que celui-ci : en cas de vol de votre remorque, vous n’êtes pas couvert. Nous vous conseillons de contacter votre assurance pour connaître ses offres concernant les remorques.</p></details>
<details><summary>La caméra de recul ou le miroir ?</summary><p>Qui n’a jamais eu de problème pour accrocher sa remorque ? Qui ne s’est jamais disputé avec celui ou celle qui voulait l’aider ? « À gauche ! » « Non, à droite ! » « Recule encore ! » Et bang, le pare-choc embouti !</p><p>Si votre véhicule tracteur est équipé d’une caméra de recul, pas de problème. Sinon, deux solutions : en faire poser une (c’est extra, mais ça coûte assez cher), ou faire poser sur votre van un miroir qui vise l’attelage, très pratique et peu onéreux. Notre atelier vous pose un tel miroir pour <b>CHF 150.-, montage compris</b>.</p></details>
<details><summary>Tarif des taxes véhicules dans le canton de Vaud</summary><p><a href="https://www.vd.ch/themes/mobilite/automobile/taxe-sur-les-vehicules-automobiles/remorques/" target="_blank" rel="noopener">Consulter les tarifs sur vd.ch →</a></p></details>"""

page("conseils/", "Conseils et questions fréquentes · Les Remorques du Moulin", "Poids sur l’attelage, permis remorque, assurance, conduite d’un van à chevaux, bien choisir son van.",
     phero([("Conseils", None)], "Questions fréquentes et conseils", "Bien choisir sa remorque, la conduire en sécurité et partir l’esprit tranquille.", "fc479223ae")
     + f"""<section class="block"><div class="wrap"><div class="svc" style="margin-bottom:30px">
<a href="{B}conseils/choisir-son-van/"><b>Quel van pour quel usage ?</b><p>Bien choisir son van selon vos chevaux et votre pratique.</p></a>
<a href="{B}conseils/conduite-van/"><b>Conduire avec un van</b><p>Vitesse, freinage, giratoires : les règles de conduite avec des chevaux.</p></a>
<a href="{B}conseils/avant-de-partir/"><b>Avant de partir</b><p>La check-list avant de prendre la route avec sa remorque.</p></a></div>
<div class="faq">{FAQ}</div></div></section>{INFO}""")


def conseil(slug, title, sub, body, bg="fc479223ae"):
    page(f"conseils/{slug}/", f"{title} · Les Remorques du Moulin", sub,
         phero([("Conseils", "conseils/"), (title, None)], title, sub, bg)
         + f'<section class="block"><div class="wrap prose" style="max-width:860px">{body}<p style="margin-top:26px"><a class="btn" href="{B}contact/">Une question ? Contactez-nous</a></p></div></section>{INFO}')


conseil("conduite-van", "Conduire avec une remorque à chevaux", "Les accidents arrivent souvent dans les descentes, les courbes et les giratoires. Quelques règles simples.", """
<p>Les faits divers relatent fréquemment des accidents avec des vans à chevaux, souvent dans les descentes ou les courbes, sans le concours d’un autre véhicule. La mode des giratoires rend la conduite de transports de chevaux (vans ou camions) nettement plus difficile, et plusieurs accidents arrivent aussi dans ces croisements.</p>
<p>Les causes des accidents peuvent être multiples, mais dans la plupart des cas, elles sont dues à la vitesse excessive.</p>
<p class="note"><b>Petit rappel :</b> vitesse maximum avec une remorque de plus de 750 kg : 80 km/h sur l’autoroute comme sur les autres routes, en dehors de toutes les autres limites (en ville ou sur les routes limitées en dessous).</p>
<h3>Règles de conduite avec des chevaux</h3>
<ul><li>Prévoir des distances de freinage au minimum doublées.</li><li>Prendre les tournants et les giratoires à vitesse réduite, en freinant au préalable.</li><li>Dans les descentes, rouler à vitesse réduite et utiliser le frein moteur.</li><li>Les chevaux qui bougent beaucoup voyagent mieux dans les remorques en diagonale, croupe en avant.</li><li>Plus le véhicule tracteur est long et lourd, moins le risque de « jack-knife » est grand.</li></ul>
<p>Personnellement, quand je conduis, je m’imagine au volant de mon attelage sur une route verglacée avec des pneus d’été. Cela permet d’adapter ma vitesse et mon mode de conduite : c’est un truc qui fonctionne assez bien.</p>
<p>Un dernier conseil : en cas de routes enneigées, montez au manège ! <b>Prudence et bonne route !</b></p>""")

conseil("choisir-son-van", "Quel van pour quel usage ?", "Bien choisir son van selon vos chevaux, votre pratique et votre véhicule tracteur.", """
<div class="faq">
<details open><summary>Les vans allemands sont-ils trop chers pour mes moyens ?</summary><p>Non ! Il existe déjà des vans deux chevaux pour moins de CHF 6’000.-, avec la qualité légendaire allemande.</p></details>
<details><summary>Je fais de l’attelage à un ou deux chevaux et j’ai un véhicule tracteur assez puissant</summary><p>Un van avec porte-calèche à l’avant.</p></details>
<details><summary>Je veux charger mes chevaux en diagonale, sellerie et volet d’ouverture sur le côté</summary><p>Un van chevaux en diagonale.</p></details>
<details><summary>J’ai plusieurs chevaux et je charge souvent seul(e)</summary><p>Un van chevaux avec sortie avant.</p></details>
<details><summary>Je cherche un van très confortable, avec une sellerie avant séparée aménageable</summary><p>Un van avec sellerie séparée.</p></details>
<details><summary>J’ai une armada de poneys et je les déplace souvent</summary><p>Des vans pouvant transporter jusqu’à 6 petits chevaux (islandais, welsh, par exemple).</p></details>
</div>
<p>Et des dizaines d’autres modèles selon vos envies : couleur, accessoires, forme…</p>
<p>Avant de vous décider, demandez-nous conseil en précisant bien vos attentes : le type de chevaux, s’ils voyagent bien ou mal (ceux qui paniquent serrés sont mieux en diagonale), et si vous roulez rarement ou intensivement.</p>
<p class="note">Un cheval de poids normal pèse environ 500 kg, un grand cheval peut facilement atteindre 750 kg, et un cheval de trait lourd jusqu’à 1’000 kg. Le poids tracté en charge de votre remorque ne doit pas dépasser le poids tractable indiqué sur le permis de circulation du véhicule tracteur.</p>
<p>Enfin, une visite sur notre parc vous permettra de voir aussi toutes les remorques d’occasion, qui sont toutes révisées, remises en état et garanties.</p>
<p><a class="btn line" href="/remorques-du-moulin/remorques/vans-chevaux/">Voir nos vans Böckmann</a></p>""")

conseil("avant-de-partir", "Avant de partir avec sa remorque", "La check-list pour prendre la route en toute sécurité.", """
<ul>
<li>Avoir un permis de conduire B pour un poids total (véhicule tracteur et remorque) n’excédant pas 3’500 kg.</li>
<li>Avoir un permis BE si le poids total du véhicule tracteur et de la remorque dépasse 3’500 kg.</li>
<li>Atteler en contrôlant que la sécurité est fermée (en général, ça fait « clic »).</li>
<li>Remonter la béquille.</li><li>Fixer le câble de sécurité.</li><li>Brancher la fiche électrique.</li>
<li>Contrôler les lumières : feux de position, clignotants, freins, feu de recul si installé.</li>
<li>Desserrer le frein à main de la remorque.</li>
<li>Vérifier que vous avez le permis de circulation de la remorque (et du véhicule tracteur, naturellement).</li>
<li>Se rappeler les règles de la circulation relatives à la conduite avec une remorque.</li>
<li>Fixer et répartir le chargement pour qu’il ne bouge pas.</li>
<li>Contrôler la fermeture des portes.</li>
<li>Et la vignette pour la remorque si vous allez sur l’autoroute.</li>
<li>Préparer son itinéraire en évitant les chemins inadéquats !</li>
</ul>
<p><b>Prudence et bonne route !</b></p>""")

# ---------------------------------------------------------------- CONTACT
page("contact/", "Contact · Les Remorques du Moulin", f"Les Remorques du Moulin SA, {ADR}. Tél. {TEL}.",
     phero([("Contact", None)], "Contact", "Une question, un devis, une location ou un rendez-vous à l’atelier ? Appelez-nous ou écrivez-nous.", "978328ea0b")
     + f"""<section class="block"><div class="wrap split"><div class="prose">
<h2 class="h2">Les Remorques du Moulin SA</h2><p>{ADR}<br>Nouveaux locaux à moins de 4 km de l’ancienne place.</p>
<p>Tél. <a href="{TEL_HREF}"><b>{TEL}</b></a><br>Fax 024 435 17 43<br><a href="mailto:{MAIL}"><b>{MAIL}</b></a></p>
{HOURS}
<div class="btns" style="margin-top:18px"><a class="btn" href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a><a class="btn line" href="{FB}" target="_blank" rel="noopener">Facebook</a></div></div>
<form class="demo"><h2 class="h2" style="font-size:1.8rem;margin:0">Vous avez une question ?</h2>
<input placeholder="Nom" required><input type="email" placeholder="E-mail" required><input placeholder="Téléphone">
<select><option>Achat d’une remorque</option><option>Location</option><option>Atelier, expertise</option><option>Pièces et accessoires</option><option>Autre</option></select>
<textarea rows="5" placeholder="Votre message"></textarea><button>Envoyer</button>
<p class="ok">Formulaire de démonstration : aucun message n’a été envoyé.</p></form>
</div></section>""")

# ---------------------------------------------------------------- CGV, liens amis
cg = gallery_imgs("conditions-generales-de-vente")
page("cgv/", "Conditions générales de vente · Les Remorques du Moulin", "Conditions générales de vente des Remorques du Moulin SA.",
     phero([("Conditions générales", None)], "Conditions générales de vente", "Nos conditions générales de vente ont évolué.", "978328ea0b")
     + '<section class="block"><div class="wrap" style="max-width:900px"><p class="note">Sur le site actuel, les conditions générales sont publiées sous forme d’images scannées. Dans le nouveau site, elles seraient remises en texte (consultable, imprimable et lisible sur mobile).</p>'
     + "".join(f'<img loading="lazy" src="{B}img/{short(i)}.webp" alt="Conditions générales, page {n + 1}" style="border:1px solid var(--line);border-radius:8px;margin:0 0 14px;background:#fff">' for n, (i, a) in enumerate(cg))
     + "</div></section>")

AMIS = [("Centre équestre d’Yverdon", "http://www.centreequestreyverdon.ch/"), ("Cheval mon ami", "http://www.chevalmonami.com/"), ("Domaine équestre d’Ogens", "http://www.domaineequestre-ogens.ch"),
        ("Dressage.ch", "http://www.dressage.ch"), ("Élevage du Boiron", "http://www.elevageduboiron.ch/"), ("Hypona", "http://www.hypona.ch/hypona/standorte/"), ("La Balzane", "http://www.labalzane.ch/412237074"),
        ("Wagneur", "http://www.wagneur.ch/"), ("Equilave", "https://equilave.ch/"), ("Garage Bovay SA", "https://www.garagebovaysa.ch/"), ("TCS Vaud, cours de conduite", "https://www.tcs.ch/fr/le-tcs/sections/vaud/content/cours/")]
page("liens-amis/", "Liens amis · Les Remorques du Moulin", "Nos partenaires et liens amis.",
     phero([("Liens amis", None)], "Liens amis", "", "978328ea0b")
     + '<section class="block"><div class="wrap"><div class="svc">' + "".join(f'<a href="{u}" target="_blank" rel="noopener"><b>{t}</b><p>{u.split("//")[1].split("/")[0].replace("www.", "")}</p></a>' for t, u in AMIS) + "</div></div></section>")


def build():
    (OUT / "style.css").write_text(CSS, encoding="utf-8")
    for path, (title, desc, body) in PAGES.items():
        d = OUT / path
        d.mkdir(parents=True, exist_ok=True)
        head = HEAD.format(title=E(title), desc=E(desc), nav=nav_html(path), B=B, TEL=TEL, TEL_HREF=TEL_HREF, MAIL=MAIL, LOGO=LOGO)
        (d / "index.html").write_text(head + body + footer().replace("{JS}", JS), encoding="utf-8")
    print(len(PAGES), "pages")


if __name__ == "__main__":
    build()
