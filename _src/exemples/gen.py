#!/usr/bin/env python3
"""Sites d'exemple Opteamize (commerces fictifs) : un site par type de commerce + démonstration interactive du concept.
Photos : Unsplash (licence Unsplash), dans photos/<id>.jpg.  Sortie : ../../exemple-<type>/index.html + img/."""
import json, html
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; RACINE = H.parents[1]; e = html.escape

def photos(slug, mapping):
    out = RACINE / f'exemple-{slug}' / 'img'; out.mkdir(parents=True, exist_ok=True)
    for nom, (pid, w, ratio) in mapping.items():
        im = Image.open(H / 'photos' / f'{pid}.jpg').convert('RGB')
        if ratio:
            W, Hh = im.size
            if W / Hh > ratio: nw = int(Hh * ratio); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, Hh))
            else: nh = int(W / ratio); im = im.crop((0, (Hh - nh) // 2, W, (Hh - nh) // 2 + nh))
        if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(out / f'{nom}.webp', quality=78, method=6)

CSS = """
:root{--fond:#fff;--fond2:#f6f2ec;--encre:#1f1b17;--doux:#6b635b;--acc:#9a3b26;--acc2:#c9a36a;--sombre:#1d1915;--r:14px;--ombre:0 12px 32px rgba(0,0,0,.09)}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;font-family:var(--corps);color:var(--encre);background:var(--fond);line-height:1.65;font-size:17px;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}a{color:inherit}
.wrap{max-width:1160px;margin:0 auto;padding:0 20px}
h1,h2,h3{font-family:var(--titre);font-weight:var(--poids,600);line-height:1.1;margin:0}
h2{font-size:clamp(2rem,4.5vw,3.1rem)}h3{font-size:1.3rem}
.sur{display:block;font-size:.8rem;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--acc);margin-bottom:12px}
.lead{font-size:1.1rem;color:var(--doux);max-width:640px;margin:14px 0 0}
section{padding:92px 0}
.alt{background:var(--fond2)}
.btn{display:inline-flex;align-items:center;gap:8px;font:inherit;font-weight:700;text-decoration:none;border-radius:var(--rb,999px);padding:13px 26px;border:2px solid transparent;cursor:pointer;transition:transform .15s,opacity .15s}
.btn:hover{transform:translateY(-2px)}
.btn-a{background:var(--acc);color:#fff}.btn-l{border-color:currentColor;background:transparent}
/* bandeau exemple */
.exemple{background:#111;color:#fff;font-size:.86rem;text-align:center;padding:8px 14px;line-height:1.35}
.exemple b{color:#ffd84d}.exemple a{color:#ffd84d;font-weight:700}
.annonce{display:none;background:var(--acc);color:#fff;text-align:center;font-weight:700;padding:10px 16px}
.annonce.on{display:block;animation:flash 1.6s}
header{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--fond) 94%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid rgba(0,0,0,.07)}
.nav{display:flex;align-items:center;gap:26px;height:72px}
.marque{font-family:var(--titre);font-size:1.5rem;font-weight:var(--poids,600);text-decoration:none;letter-spacing:.01em;white-space:nowrap}
.marque small{display:block;font-family:var(--corps);font-size:.68rem;letter-spacing:.2em;text-transform:uppercase;color:var(--doux);font-weight:600;margin-top:-2px}
.nav nav{display:flex;gap:22px;margin-left:auto}
.nav nav a{text-decoration:none;font-weight:600;font-size:.98rem}
.nav nav a:hover{color:var(--acc)}
.nav .btn{padding:10px 18px;font-size:.92rem}
.burger{display:none;margin-left:auto;background:none;border:0;padding:8px;cursor:pointer;color:inherit}
@media(max-width:940px){.nav nav{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;gap:0;background:var(--fond);padding:6px 20px 16px;border-bottom:1px solid rgba(0,0,0,.08)}
.nav nav.ouvert{display:flex}.nav nav a{padding:11px 0;font-size:1.15rem}.burger{display:block}.nav>.btn{display:none}}
.hero{position:relative;min-height:min(86vh,780px);display:flex;align-items:flex-end;color:#fff;background:#222 var(--hero) center/cover}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.1) 25%,rgba(0,0,0,.72))}
.hero .wrap{position:relative;width:100%;padding-bottom:80px}
.hero h1{font-size:clamp(2.7rem,7.5vw,5.6rem);max-width:860px}
.hero p{font-size:clamp(1.05rem,2vw,1.25rem);max-width:600px;margin:18px 0 28px;opacity:.93}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap}
.deux{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.deux img{border-radius:var(--r);box-shadow:var(--ombre)}
.deux p{color:var(--doux)}
.chiffres{display:flex;gap:34px;flex-wrap:wrap;margin-top:24px}
.chiffres b{display:block;font-family:var(--titre);font-size:2rem;color:var(--acc);line-height:1}
.chiffres span{font-size:.9rem;color:var(--doux)}
/* listes à prix */
.onglets{display:flex;gap:8px;flex-wrap:wrap;margin:34px 0 26px}
.onglet{font:inherit;font-weight:700;padding:9px 18px;border-radius:999px;border:2px solid var(--encre);background:transparent;cursor:pointer;color:var(--encre)}
.onglet[aria-selected=true]{background:var(--encre);color:var(--fond)}
.carte{display:grid;grid-template-columns:1fr 1fr;gap:6px 56px}
.carte[hidden]{display:none}
.plat{display:flex;gap:12px;align-items:baseline;padding:14px 0;border-bottom:1px dashed rgba(0,0,0,.15)}
.plat div{flex:1}.plat b{font-weight:700}.plat small{display:block;color:var(--doux);font-size:.92rem}
.plat .px{font-weight:700;color:var(--acc);white-space:nowrap}
.encadre{margin-top:40px;background:var(--sombre);color:#fff;border-radius:var(--r);padding:28px 32px;display:flex;gap:24px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.encadre .sur{color:var(--acc2);margin:0 0 4px}
.encadre h3{font-size:1.6rem}
.encadre .px{font-family:var(--titre);font-size:2rem;color:var(--acc2)}
/* grilles */
.grille{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:22px;margin-top:40px}
.tuile{background:var(--fond);border-radius:var(--r);overflow:hidden;box-shadow:var(--ombre)}
.alt .tuile{background:#fff}
.tuile img{aspect-ratio:4/5;object-fit:cover;width:100%}
.tuile .tx{padding:14px 16px 18px}
.tuile b{display:block;font-family:var(--titre);font-size:1.2rem;font-weight:var(--poids,600)}
.tuile span{color:var(--doux);font-size:.93rem}
.tuile .px{color:var(--acc);font-weight:700}
.tuile .etiq{position:absolute;top:12px;left:12px;background:var(--acc);color:#fff;font-size:.78rem;font-weight:700;padding:4px 10px;border-radius:999px}
.tuile{position:relative}
.galerie{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:40px}
.galerie img{aspect-ratio:1;object-fit:cover;width:100%;border-radius:10px}
.galerie img:first-child{grid-column:span 2;grid-row:span 2}
.cartes3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:40px}
.bloc{background:#fff;border-radius:var(--r);padding:26px;box-shadow:var(--ombre)}
.bloc .quand{font-weight:700;color:var(--acc);font-size:.9rem;text-transform:uppercase;letter-spacing:.08em}
.bloc p{color:var(--doux);margin:8px 0 0}
.avis{font-size:1.05rem}.avis p{color:var(--encre)}.avis small{display:block;margin-top:12px;color:var(--doux)}
.etoiles{color:#e3a008;letter-spacing:2px}
/* infos pratiques */
.infos{display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px}
.horaires{width:100%;border-collapse:collapse;margin-top:10px}
.horaires td{padding:7px 0;border-bottom:1px solid rgba(0,0,0,.08)}
.horaires td:last-child{text-align:right;font-weight:700}
.dark .horaires td{border-color:rgba(255,255,255,.12)}
.dark{background:var(--sombre);color:#f3eee8}.dark h2,.dark h3{color:#fff}.dark .lead,.dark p{color:#cfc6bc}
form{background:#fff;color:var(--encre);border-radius:var(--r);padding:28px;box-shadow:var(--ombre)}
.champs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}
.plein{grid-column:1/-1}
label{display:flex;flex-direction:column;gap:5px;font-size:.85rem;font-weight:700;color:var(--doux)}
input,select,textarea{font:inherit;font-size:1rem;padding:11px 13px;border-radius:10px;border:1.5px solid #e2dcd5;background:#fcfaf8;color:var(--encre)}
input:focus,select:focus,textarea:focus{outline:2px solid var(--acc);border-color:var(--acc)}
form .btn{width:100%;justify-content:center;margin-top:18px}
.ok{display:none;margin:12px 0 0;font-weight:700;color:#2f7d32}
.plan{width:100%;height:100%;min-height:300px;border:0;border-radius:var(--r)}
footer{background:#0f0d0b;color:#a59d94;padding:30px 0;font-size:.9rem}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:#ffd84d}
/* concept */
.concept{background:linear-gradient(160deg,#151a2e,#232a48);color:#fff}
.concept h2{color:#fff}.concept .lead{color:#c8cde3}
.concept .sur{color:#ffd84d}
.c-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:60px;align-items:center}
.etapes{display:grid;gap:14px;margin-top:28px}
.etape{display:flex;gap:16px;align-items:flex-start;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:14px;padding:14px 18px}
.etape i{flex:none;font-style:normal;width:34px;height:34px;border-radius:50%;background:#ffd84d;color:#151a2e;font-weight:800;display:flex;align-items:center;justify-content:center}
.etape b{display:block}.etape span{color:#c8cde3;font-size:.95rem}
.tel{width:330px;max-width:100%;margin:0 auto;background:#0b0d17;border-radius:42px;padding:12px;box-shadow:0 30px 60px rgba(0,0,0,.45),inset 0 0 0 2px #333a55}
.ecran{background:#f2f2f7;border-radius:32px;overflow:hidden;height:540px;display:flex;flex-direction:column;color:#111}
.tete{background:#fff;padding:14px 16px 10px;border-bottom:1px solid #e5e5ea;display:flex;gap:10px;align-items:center}
.tete .av{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#d97757,#f0a37f);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800}
.tete b{font-size:.95rem;display:block;line-height:1.1}.tete small{color:#34c759;font-size:.75rem}
.fil{flex:1;overflow-y:auto;padding:14px 12px;display:flex;flex-direction:column;gap:8px;font-size:.92rem;line-height:1.4}
.bulle{max-width:82%;padding:9px 13px;border-radius:18px;animation:pop .25s ease-out}
.moi{align-self:flex-end;background:#0a84ff;color:#fff;border-bottom-right-radius:5px}
.ia{align-self:flex-start;background:#fff;border-bottom-left-radius:5px;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.ia a{color:#0a84ff;font-weight:700;text-decoration:none;cursor:pointer}
.tape{display:inline-flex;gap:4px}.tape span{width:7px;height:7px;border-radius:50%;background:#999;animation:tape 1s infinite}
.tape span:nth-child(2){animation-delay:.15s}.tape span:nth-child(3){animation-delay:.3s}
.saisie{background:#fff;border-top:1px solid #e5e5ea;padding:10px 12px;color:#999;font-size:.88rem}
.essais{margin-top:24px}
.essais p{font-weight:700;margin:0 0 10px;color:#fff}
.essais button{display:block;width:100%;text-align:left;font:inherit;font-size:.95rem;background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:12px;padding:11px 14px;margin-bottom:8px;cursor:pointer}
.essais button:hover:not(:disabled){background:rgba(255,216,77,.16);border-color:#ffd84d}
.essais button:disabled{opacity:.45;cursor:default}
.essais button:before{content:"💬  "}
.offre{margin-top:26px;display:flex;gap:12px;flex-wrap:wrap}
.offre .btn-a{background:#ffd84d;color:#151a2e}
.nouveau{animation:flash 2.4s}
@keyframes flash{0%,30%{box-shadow:0 0 0 4px #ffd84d;background-color:#fff6c8}100%{box-shadow:0 0 0 0 transparent}}
@keyframes pop{from{transform:scale(.9);opacity:0}}
@keyframes tape{50%{opacity:.25}}
@media(max-width:900px){section{padding:68px 0}.deux,.c-grid,.infos{grid-template-columns:1fr;gap:36px}.carte{grid-template-columns:1fr}.cartes3{grid-template-columns:1fr}.galerie{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){body{font-size:16px}.exemple{font-size:.76rem}.champs{grid-template-columns:1fr}form{padding:20px}.grille{grid-template-columns:repeat(2,1fr);gap:12px}.tuile .tx{padding:10px 12px 14px}.tuile b{font-size:1.05rem}.hero{min-height:600px}.ecran{height:480px}}
"""

JS = r"""
const burger=document.querySelector('.burger'),menu=document.getElementById('menu');
burger.addEventListener('click',()=>{const o=menu.classList.toggle('ouvert');burger.setAttribute('aria-expanded',o)});
menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{menu.classList.remove('ouvert');burger.setAttribute('aria-expanded',false)}));
const tabs=[...document.querySelectorAll('[role=tab]')];
tabs.forEach(t=>t.addEventListener('click',()=>tabs.filter(x=>x.parentNode===t.parentNode).forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);document.getElementById(x.getAttribute('aria-controls')).hidden=!on})));
document.querySelectorAll('form[data-ex]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const ok=f.querySelector('.ok');ok.style.display='block';ok.textContent=f.dataset.ex}));
// démonstration du concept
const fil=document.getElementById('fil');
const dormir=ms=>new Promise(r=>setTimeout(r,ms));
function bulle(cls,html){const b=document.createElement('div');b.className='bulle '+cls;b.innerHTML=html;fil.appendChild(b);fil.scrollTop=fil.scrollHeight;return b}
function surligner(el){if(!el)return;el.classList.remove('nouveau');void el.offsetWidth;el.classList.add('nouveau');el.scrollIntoView({behavior:'smooth',block:'center'})}
document.querySelectorAll('.essais button').forEach(b=>b.addEventListener('click',async()=>{
  const a=ACTIONS[b.dataset.i];document.querySelectorAll('.essais button').forEach(x=>x.disabled=true);
  if(innerWidth<900){document.querySelector('.tel').scrollIntoView({behavior:'smooth',block:'center'});await dormir(500)}
  bulle('moi',a.demande);await dormir(700);
  const t=bulle('ia','<span class="tape"><span></span><span></span><span></span></span>');await dormir(1600);
  const cible=a.faire();t.innerHTML=a.reponse+'<br><a role="button" tabindex="0">Voir sur le site ↓</a>';
  const voir=t.querySelector('a');voir.addEventListener('click',()=>surligner(cible));voir.addEventListener('keydown',e=>{if(e.key==='Enter')surligner(cible)});
  fil.scrollTop=fil.scrollHeight;b.dataset.fait=1;
  document.querySelectorAll('.essais button').forEach(x=>x.disabled=!!x.dataset.fait);
}));
"""

def page(s):
    nav = ''.join(f'<a href="#{a}">{e(n)}</a>' for a, n in s['nav'])
    essais = ''.join(f'<button type="button" data-i="{i}">{e(a["demande"])}</button>' for i, a in enumerate(s['actions_txt']))
    concept = f'''<section class="concept" id="concept"><div class="wrap c-grid">
<div><span class="sur">Le concept Opteamize</span><h2>Ce site se modifie par simple message</h2>
<p class="lead">Pas d'interface compliquée, pas de webmaster à relancer : le commerçant écrit à son assistant IA (Claude ou ChatGPT) depuis son téléphone, et le site est mis à jour.</p>
<div class="etapes"><div class="etape"><i>1</i><div><b>Vous écrivez ce que vous voulez changer</b><span>Comme un message à un employé : un plat, un prix, un horaire, une photo.</span></div></div>
<div class="etape"><i>2</i><div><b>L'IA fait la modification</b><span>Elle a accès à votre site, et seulement à votre site.</span></div></div>
<div class="etape"><i>3</i><div><b>C'est en ligne</b><span>Vous vérifiez l'aperçu, vous validez, vos clients le voient.</span></div></div></div>
<div class="essais"><p>Essayez, touchez une demande :</p>{essais}</div>
<div class="offre"><a class="btn btn-a" href="https://opteamize.ch">Je veux le même pour mon commerce</a></div></div>
<div class="tel" aria-label="Simulation d'une conversation avec l'assistant IA"><div class="ecran"><div class="tete"><span class="av">IA</span><div><b>Assistant du site</b><small>en ligne</small></div></div>
<div class="fil" id="fil" aria-live="polite"><div class="bulle ia">Bonjour ! Que voulez-vous changer sur le site de {e(s["nom"])} aujourd'hui ?</div></div>
<div class="saisie">Écrire un message…</div></div></div></div></section>'''
    theme = ''.join(f'--{k}:{v};' for k, v in s['theme'].items())
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(s["nom"])} · {e(s["type"])} (exemple Opteamize)</title>
<meta name="description" content="Exemple de site pour {e(s["type"].lower())}, réalisé par Opteamize. Commerce fictif.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{s["fonts"]}&display=swap" rel="stylesheet">
<style>{CSS}:root{{{theme}--hero:url(img/hero.webp)}}{s.get("css","")}</style>
<script defer src="https://stats.eliorpap.fr/script.js" data-website-id="c527fc52-5570-4611-a9e8-56e4c7506f9c"></script>
<script defer src="/suivi.js"></script>
</head><body>
<div class="exemple"><b>Exemple de site</b> pour {e(s["type"].lower())}, réalisé par Opteamize · commerce fictif · <a href="#concept">Voir comment il se modifie ↓</a></div>
<div class="annonce" id="annonce"></div>
<header><div class="wrap nav"><a class="marque" href="#top">{e(s["nom"])}<small>{e(s["sous"])}</small></a>
<nav id="menu" aria-label="Menu principal">{nav}</nav><a class="btn btn-a" href="{s["cta"][1]}">{e(s["cta"][0])}</a>
<button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></header>
<main id="top">{s["corps"]}{concept}{s["fin"]}</main>
<footer><div class="wrap"><span>{e(s["nom"])} · {e(s["adresse"])} · commerce fictif</span><span>Site d'exemple réalisé par <a href="https://opteamize.ch">Opteamize</a> · photos Unsplash</span></div></footer>
<script>const ACTIONS=[{s["actions_js"]}];{JS}</script>
</body></html>'''

def infos(s, horaires, form_titre, form_champs, form_btn, form_ex):
    h = ''.join(f'<tr id="h-{i}"><td>{e(j)}</td><td>{e(v)}</td></tr>' for i, (j, v) in enumerate(horaires))
    return f'''<section class="dark" id="infos"><div class="wrap infos">
<div><span class="sur" style="color:var(--acc2)">Infos pratiques</span><h2>Venez nous voir</h2>
<p style="margin-top:16px">{e(s["adresse"])}<br><a href="tel:+41210000000">021 000 00 00</a> · <a href="mailto:bonjour@exemple.ch">bonjour@exemple.ch</a></p>
<table class="horaires" aria-label="Horaires">{h}</table></div>
<iframe class="plan" title="Plan" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=6.622,46.518,6.638,46.526&layer=mapnik"></iframe>
<form data-ex="{e(form_ex)}" id="reserver"><h3>{e(form_titre)}</h3><div class="champs">{form_champs}</div><button class="btn btn-a" type="submit">{e(form_btn)}</button><p class="ok" role="status"></p></form>
</div></section>'''

def carte(prefix, cats):
    t = ''.join(f'<button class="onglet" role="tab" id="t-{prefix}{i}" aria-controls="p-{prefix}{i}" aria-selected="{str(i == 0).lower()}">{e(c)}</button>' for i, (c, _) in enumerate(cats))
    p = ''.join(f'<div class="carte" role="tabpanel" id="p-{prefix}{i}" aria-labelledby="t-{prefix}{i}"{"" if i == 0 else " hidden"}>' + ''.join(
        f'<div class="plat" id="i-{k}"><div><b>{e(n)}</b><small>{e(d)}</small></div><span class="px">{e(px)}</span></div>' for k, n, d, px in items) + '</div>' for i, (_, items) in enumerate(cats))
    return f'<div class="onglets" role="tablist">{t}</div>{p}'

def tuiles(items):
    return ''.join(f'<div class="tuile" id="p-{k}"><img src="img/{img}.webp" alt="{e(n)}" loading="lazy"><div class="tx"><b>{e(n)}</b><span>{e(d)}</span>{f" · <span class=px>{e(px)}</span>" if px else ""}</div></div>' for k, img, n, d, px in items)

SITES = []
# ---------------------------------------------------------------- RESTAURANT
r = dict(slug='restaurant', nom='Le Comptoir des Saisons', sous='Bistrot de saison', type='Restaurant', adresse='Rue de l’Exemple 12, 1003 Lausanne',
 fonts='family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;700', theme={'titre': 'Fraunces,serif', 'corps': 'Inter,sans-serif', 'acc': '#9a3b26', 'acc2': '#d8a75b', 'fond2': '#f6f0e7', 'sombre': '#221a15'},
 nav=[('carte', 'La carte'), ('midi', 'Midi'), ('maison', 'La maison'), ('infos', 'Infos'), ('concept', 'Le concept')], cta=('Réserver', '#reserver'),
 photos={'hero': ('1414235077428-338989a2e8c0', 1920, None), 'salle': ('1517248135467-4c7edcad34c4', 1100, 4/5), 'chef': ('1577219491135-ce391730fb2c', 900, 4/5),
  'g1': ('1559339352-11d035aa65de', 1000, 1), 'g2': ('1504674900247-0877df9cc836', 600, 1), 'g3': ('1600891964092-4316c288032e', 600, 1), 'g4': ('1473093295043-cdd812d0e601', 600, 1), 'g5': ('1476224203421-9ac39bcb3327', 600, 1)})
r['corps'] = f'''<section class="hero"><div class="wrap"><h1>Une cuisine de saison, au cœur de Lausanne</h1><p>Produits du marché, vins de la région et une ardoise qui change chaque semaine. Midi et soir, du mardi au samedi.</p>
<div class="cta"><a class="btn btn-a" href="#reserver">Réserver une table</a><a class="btn btn-l" href="#carte">Voir la carte</a></div></div></section>
<section id="maison"><div class="wrap deux"><div><span class="sur">La maison</span><h2>Simple, frais, fait ici</h2>
<p class="lead">Au Comptoir, la carte suit le rythme des producteurs : légumes de la plaine, viande du Gros-de-Vaud, poissons du lac quand la pêche est bonne.</p>
<p>Tout est cuisiné sur place, des fonds de sauce aux desserts. Une salle de 40 couverts et, dès les beaux jours, une terrasse ombragée.</p>
<div class="chiffres"><div><b>40</b><span>couverts</span></div><div><b>100 %</b><span>fait maison</span></div><div><b>5</b><span>producteurs partenaires</span></div></div></div>
<img src="img/salle.webp" alt="La salle du restaurant" loading="lazy"></div></section>
<section class="alt" id="carte"><div class="wrap"><span class="sur">La carte</span><h2>Ce que l'on cuisine en ce moment</h2>
{carte("c", [("Entrées", [("veloute", "Velouté de courge", "Huile de noisette, graines torréfiées", "14.–"), ("burrata", "Burrata crémeuse", "Betteraves rôties, vinaigrette aux agrumes", "18.–"), ("tartare", "Tartare de bœuf", "Coupé au couteau, condiments maison", "19.–"), ("salade", "Salade du marché", "Selon l'arrivage", "12.–")]),
 ("Plats", [("perche", "Filets de perche du lac", "Beurre citronné, pommes allumettes", "36.–"), ("joue", "Joue de bœuf braisée", "Purée à l'huile d'olive, jus corsé", "34.–"), ("risotto", "Risotto aux champignons", "Parmesan 24 mois, persil plat", "28.–"), ("tartare-plat", "Tartare de bœuf, frites", "Version plat, 180 g", "29.–")]),
 ("Desserts", [("tarte", "Tarte fine aux pommes", "Glace vanille de Bourbon", "12.–"), ("mousse", "Mousse au chocolat noir", "Fleur de sel, tuile croustillante", "11.–"), ("fromages", "Assiette de fromages", "De la fromagerie du coin", "14.–")])])}
<div class="encadre" id="midi"><div><span class="sur">Menu de midi · mardi à vendredi</span><h3 id="plat-du-jour">Plat du jour : émincé de volaille, riz pilaf</h3><span style="color:#cfc6bc">Avec salade ou soupe et café</span></div><span class="px">23.–</span></div></div></section>
<section><div class="wrap"><span class="sur">En images</span><h2>La salle, la terrasse, l'assiette</h2>
<div class="galerie"><img src="img/g1.webp" alt="La terrasse" loading="lazy"><img src="img/g2.webp" alt="Assiettes à partager" loading="lazy"><img src="img/g3.webp" alt="Pièce de bœuf et frites" loading="lazy"><img src="img/g4.webp" alt="Salade de pâtes" loading="lazy"><img src="img/g5.webp" alt="Plat à partager" loading="lazy"></div>
<div class="deux" style="margin-top:70px"><img src="img/chef.webp" alt="Le chef en cuisine" loading="lazy"><div><span class="sur">Le chef</span><h2>Une cuisine qui suit le marché</h2><p class="lead">« Je fais ma carte le lundi matin, après avoir appelé mes producteurs. Ce qui est bon cette semaine finit dans l'assiette. »</p></div></div></div></section>'''
r['fin'] = infos(r, [('Lundi', 'Fermé'), ('Mardi – vendredi', '11h30–14h · 18h30–22h'), ('Samedi', '18h30–23h'), ('Dimanche', 'Fermé')], 'Réserver une table',
 '<label>Nom<input name="nom" required></label><label>Téléphone<input name="tel" type="tel"></label><label>Date<input name="date" type="date"></label><label>Personnes<select name="n"><option>2</option><option>3</option><option>4</option><option>5</option><option>6 et +</option></select></label><label class="plein">Heure<select name="h"><option>12h00</option><option>12h30</option><option>19h00</option><option>19h30</option><option>20h30</option></select></label>',
 'Envoyer la demande', 'Exemple : sur votre site, la demande de réservation arrive directement par e-mail ou par SMS.')
r['actions_txt'] = [{'demande': 'Mets en plat du jour demain : risotto aux cèpes, 24.–'}, {'demande': 'On est fermés le lundi 24 novembre, mets un bandeau'}, {'demande': 'Le filet de perche passe à 38.–'}]
r['actions_js'] = '''{demande:"Mets en plat du jour demain : risotto aux cèpes, 24.–",reponse:"C'est fait ✅ Le plat du jour est mis à jour sur le site.",faire(){const h=document.getElementById('plat-du-jour');h.textContent='Plat du jour : risotto aux cèpes';h.closest('.encadre').querySelector('.px').textContent='24.–';return h.closest('.encadre')}},
{demande:"On est fermés le lundi 24 novembre, mets un bandeau",reponse:"C'est en ligne ✅ Un bandeau s'affiche en haut de toutes les pages.",faire(){const a=document.getElementById('annonce');a.textContent='Exceptionnellement fermé le lundi 24 novembre. Merci de votre compréhension !';a.classList.add('on');return a}},
{demande:"Le filet de perche passe à 38.–",reponse:"Prix mis à jour ✅ Filets de perche du lac : 38.–",faire(){document.getElementById('t-c1').click();const p=document.getElementById('i-perche');p.querySelector('.px').textContent='38.–';return p}}'''
SITES.append(r)
# ---------------------------------------------------------------- CAFÉ-BAR
c = dict(slug='cafe', nom='Café Tilleul', sous='Café · brunch · bar', type='Café-bar', adresse='Place de l’Exemple 3, 1003 Lausanne',
 fonts='family=DM+Serif+Display&family=Manrope:wght@400;600;700', theme={'titre': '"DM Serif Display",serif', 'poids': '400', 'corps': 'Manrope,sans-serif', 'acc': '#2f6b4f', 'acc2': '#e0b45a', 'fond2': '#f1f3ec', 'sombre': '#16241d'},
 nav=[('carte', 'La carte'), ('brunch', 'Brunch'), ('soirees', 'Soirées'), ('infos', 'Infos'), ('concept', 'Le concept')], cta=('Réserver le brunch', '#reserver'),
 photos={'hero': ('1554118811-1e0d58224f24', 1920, None), 'latte': ('1495474472287-4d71bcdd2085', 1100, 4/5), 'brunch': ('1525610553991-2bede1a236e2', 1100, 3/2),
  'g1': ('1600093463592-8e36ae95ef56', 1000, 1), 'g2': ('1509042239860-f550ce710b93', 600, 1), 'g3': ('1453614512568-c4024d13c247', 600, 1), 'g4': ('1470337458703-46ad1756a187', 600, 1), 'g5': ('1514933651103-005eec06c04b', 600, 1)})
c['corps'] = f'''<section class="hero"><div class="wrap"><h1>Le café du quartier, du matin au soir</h1><p>Espresso de torréfacteur local, brunch le week-end et apéro en terrasse quand le soleil le permet.</p>
<div class="cta"><a class="btn btn-a" href="#carte">Voir la carte</a><a class="btn btn-l" href="#brunch">Le brunch</a></div></div></section>
<section id="maison"><div class="wrap deux"><img src="img/latte.webp" alt="Cafés latte sur une table" loading="lazy"><div><span class="sur">Bienvenue</span><h2>Un café, une table, le temps de vivre</h2>
<p class="lead">Notre café vient d'un torréfacteur à 20 km d'ici, nos pâtisseries de la boulangerie d'en face. Le reste, on le prépare derrière le comptoir.</p>
<p>Wi-Fi gratuit, prises à chaque table et grands espaces le matin pour travailler. Le soir, on baisse la lumière et on sort les verres.</p></div></div></section>
<section class="alt" id="carte"><div class="wrap"><span class="sur">La carte</span><h2>À boire et à grignoter</h2>
{carte("k", [("Cafés", [("espresso", "Espresso", "Assemblage maison", "3.80"), ("cappu", "Cappuccino", "Lait entier ou d'avoine", "5.20"), ("flat", "Flat white", "Double ristretto", "5.80"), ("chai", "Chai latte", "Épices infusées sur place", "5.90")]),
 ("Boissons fraîches", [("citronnade", "Citronnade maison", "Citron, menthe, sirop d'agave", "5.50"), ("ice", "Iced latte", "Sur glace, sirop au choix", "6.20"), ("kombucha", "Kombucha", "Brassé à Lausanne", "6.50"), ("jus", "Jus pressé", "Orange ou pomme-gingembre", "6.80")]),
 ("À grignoter", [("croissant", "Croissant au beurre", "De la boulangerie d'en face", "2.80"), ("banana", "Banana bread", "Toasté, beurre salé", "5.50"), ("toast", "Avocado toast", "Pain au levain, œuf mollet", "14.50"), ("cookie", "Cookie choco-noisette", "Fait maison", "3.90")])])}</div></section>
<section id="brunch"><div class="wrap deux"><div><span class="sur">Samedi et dimanche, 9h–14h</span><h2>Le brunch du week-end</h2>
<p class="lead">Boisson chaude, jus pressé, viennoiserie, assiette salée au choix et petit dessert.</p><div class="chiffres"><div><b>32.–</b><span>par personne</span></div><div><b>16.–</b><span>enfant (– 12 ans)</span></div></div>
<p style="margin-top:22px"><a class="btn btn-a" href="#reserver">Réserver une table</a></p></div><img src="img/brunch.webp" alt="Le café plein pour le brunch" loading="lazy"></div></section>
<section class="alt" id="soirees"><div class="wrap"><span class="sur">Le soir</span><h2>Les soirées au Tilleul</h2><div class="cartes3" id="evenements">
<div class="bloc"><span class="quand">Tous les jeudis · 18h</span><h3>Afterwork</h3><p>Planche à partager et verre de blanc du coin à prix doux.</p></div>
<div class="bloc"><span class="quand">Vendredi 21 novembre · 20h</span><h3>Soirée vinyles</h3><p>On ressort la platine : soul, funk et jazz jusqu'à minuit.</p></div>
<div class="bloc"><span class="quand">Un mardi par mois · 19h</span><h3>Quiz du quartier</h3><p>Par équipes de 2 à 5. Inscription au comptoir.</p></div></div>
<div class="galerie"><img src="img/g1.webp" alt="Terrasse végétalisée" loading="lazy"><img src="img/g2.webp" alt="Latte art" loading="lazy"><img src="img/g3.webp" alt="Le comptoir" loading="lazy"><img src="img/g4.webp" alt="Cocktail du soir" loading="lazy"><img src="img/g5.webp" alt="Le bar le soir" loading="lazy"></div></div></section>'''
c['fin'] = infos(c, [('Lundi – vendredi', '7h30–23h'), ('Samedi', '9h–00h'), ('Dimanche', '9h–18h')], 'Réserver pour le brunch',
 '<label>Nom<input name="nom" required></label><label>Téléphone<input name="tel" type="tel"></label><label>Jour<select><option>Samedi</option><option>Dimanche</option></select></label><label>Personnes<select><option>2</option><option>3</option><option>4</option><option>5 et +</option></select></label>',
 'Réserver', 'Exemple : sur votre site, la réservation arrive directement par e-mail.')
c['actions_txt'] = [{'demande': 'Ajoute une soirée : concert acoustique vendredi 28 novembre à 20h'}, {'demande': 'Le dimanche on ferme à 16h maintenant'}, {'demande': 'Ajoute le cheesecake au yuzu à 6.50 dans la carte'}]
c['actions_js'] = '''{demande:"Ajoute une soirée : concert acoustique vendredi 28 novembre à 20h",reponse:"C'est ajouté ✅ La soirée apparaît dans « Les soirées au Tilleul ».",faire(){const d=document.createElement('div');d.className='bloc';d.innerHTML='<span class="quand">Vendredi 28 novembre · 20h</span><h3>Concert acoustique</h3><p>Guitare-voix au coin du comptoir. Entrée libre, chapeau à la sortie.</p>';const g=document.getElementById('evenements');g.prepend(d);return d}},
{demande:"Le dimanche on ferme à 16h maintenant",reponse:"Horaires mis à jour ✅ Dimanche : 9h–16h.",faire(){const r=document.getElementById('h-2');r.lastChild.textContent='9h–16h';return r.closest('table')}},
{demande:"Ajoute le cheesecake au yuzu à 6.50 dans la carte",reponse:"Ajouté à la carte ✅ Rubrique « À grignoter ».",faire(){document.getElementById('t-k2').click();const d=document.createElement('div');d.className='plat';d.innerHTML='<div><b>Cheesecake au yuzu</b><small>Nouveau, fait maison</small></div><span class="px">6.50</span>';document.getElementById('p-k2').prepend(d);return d}}'''
SITES.append(c)
# ---------------------------------------------------------------- BOUTIQUE
b = dict(slug='boutique', nom='Maison Lin', sous='Mode & accessoires', type='Boutique de vêtements', adresse='Rue de l’Exemple 27, 1003 Lausanne',
 fonts='family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600', theme={'titre': '"Cormorant Garamond",serif', 'corps': 'Jost,sans-serif', 'acc': '#8a5a44', 'acc2': '#d9b99b', 'fond2': '#f4efe9', 'sombre': '#2a2420', 'rb': '0'},
 nav=[('nouveautes', 'Nouveautés'), ('maison', 'La boutique'), ('cadeau', 'Carte cadeau'), ('infos', 'Infos'), ('concept', 'Le concept')], cta=('Venir en boutique', '#infos'),
 photos={'hero': ('1441986300917-64674bd600d8', 1920, None), 'portant': ('1490481651871-ab68de25d43d', 1100, 4/5), 'lookbook': ('1515886657613-9f3515b0c78f', 900, 4/5),
  'p1': ('1445205170230-053b83016050', 700, 4/5), 'p2': ('1523381210434-271e8be1f52b', 700, 4/5), 'p3': ('1489987707025-afc232f7ea0f', 700, 4/5), 'p4': ('1525507119028-ed4c629a60a3', 700, 4/5),
  'p5': ('1515562141207-7a88fb7ce338', 700, 4/5), 'p6': ('1567401893414-76b7b1e5a7a5', 700, 4/5), 'p7': ('1556905055-8f358a7a47b2', 700, 4/5)})
b['corps'] = f'''<section class="hero"><div class="wrap"><h1>Des pièces choisies, faites pour durer</h1><p>Une sélection de créateurs européens, des matières naturelles et des conseils sans pression, au cœur de Lausanne.</p>
<div class="cta"><a class="btn btn-a" href="#nouveautes">Voir les nouveautés</a><a class="btn btn-l" href="#infos">Horaires et accès</a></div></div></section>
<section id="nouveautes"><div class="wrap"><span class="sur">Arrivages de la semaine</span><h2>Nouveautés</h2><p class="lead">Un aperçu de ce qui vous attend en boutique. Réservation possible par téléphone.</p>
<div class="grille" id="produits">{tuiles([("manteau", "p1", "Manteau en laine", "Camel, coupe droite", "289.–"), ("tshirt", "p2", "T-shirt coton bio", "Trois coloris", "45.–"), ("chemise", "p3", "Chemise en lin", "Blanc cassé", "119.–"),
 ("pochette", "p4", "Sac en cuir", "Cuir végétal, fait main", "165.–"), ("collier", "p5", "Collier de perles", "Perles d'eau douce", "95.–"), ("robe", "p6", "Robe fluide", "Viscose imprimée", "139.–")])}</div></div></section>
<section class="alt" id="maison"><div class="wrap deux"><img src="img/portant.webp" alt="Portant de vêtements en boutique" loading="lazy"><div><span class="sur">La boutique</span><h2>Moins, mais mieux</h2>
<p class="lead">Chez Maison Lin, chaque pièce est choisie pour sa matière, sa coupe et son origine. Nous travaillons avec une dizaine de petites marques, dont trois ateliers suisses.</p>
<div class="chiffres"><div><b>12</b><span>marques indépendantes</span></div><div><b>3</b><span>ateliers suisses</span></div><div><b>0</b><span>pression à l'achat</span></div></div></div></div></section>
<section id="cadeau"><div class="wrap deux"><div><span class="sur">Pour offrir</span><h2>La carte cadeau</h2><p class="lead">Du montant de votre choix, valable un an, utilisable en plusieurs fois. Emballée sur place, ou envoyée par la poste.</p>
<p style="margin-top:22px"><a class="btn btn-a" href="#infos">Nous contacter</a></p></div><img src="img/lookbook.webp" alt="Tenue de la saison" loading="lazy"></div></section>'''
b['fin'] = infos(b, [('Lundi', '13h30–18h30'), ('Mardi – vendredi', '10h–18h30'), ('Samedi', '10h–17h'), ('Dimanche', 'Fermé')], 'Réserver une pièce',
 '<label>Nom<input name="nom" required></label><label>Téléphone<input name="tel" type="tel"></label><label class="plein">Article et taille<input name="article" placeholder="Ex. : manteau en laine, taille M"></label>',
 'Réserver', 'Exemple : sur votre site, la demande arrive directement par e-mail.')
b['actions_txt'] = [{'demande': 'Ajoute la veste en jean à 149.– dans les nouveautés'}, {'demande': 'Soldes : -30 % sur les manteaux ce week-end, mets un bandeau'}, {'demande': 'Le sac en cuir est épuisé'}]
b['actions_js'] = '''{demande:"Ajoute la veste en jean à 149.– dans les nouveautés",reponse:"C'est en ligne ✅ La veste est la première des nouveautés.",faire(){const d=document.createElement('div');d.className='tuile';d.innerHTML='<img src="img/p7.webp" alt="Veste en jean"><div class="tx"><b>Veste en jean</b><span>Denim brut, unisexe</span> · <span class="px">149.–</span></div>';document.getElementById('produits').prepend(d);return d}},
{demande:"Soldes : -30 % sur les manteaux ce week-end, mets un bandeau",reponse:"Bandeau ajouté ✅ Il s'affiche en haut du site.",faire(){const a=document.getElementById('annonce');a.textContent='Ce week-end : -30 % sur tous les manteaux, en boutique';a.classList.add('on');return a}},
{demande:"Le sac en cuir est épuisé",reponse:"C'est indiqué ✅ Le sac affiche « Épuisé ».",faire(){const t=document.getElementById('p-pochette');if(!t.querySelector('.etiq')){const s=document.createElement('span');s.className='etiq';s.textContent='Épuisé';t.prepend(s);t.querySelector('img').style.opacity=.55}return t}}'''
SITES.append(b)
# ---------------------------------------------------------------- SALON
s = dict(slug='salon', nom='Studio Nuance', sous='Coiffure & beauté', type='Salon de coiffure', adresse='Avenue de l’Exemple 8, 1003 Lausanne',
 fonts='family=Playfair+Display:wght@500;600&family=Outfit:wght@400;500;700', theme={'titre': '"Playfair Display",serif', 'corps': 'Outfit,sans-serif', 'acc': '#b0566a', 'acc2': '#e8b4bf', 'fond2': '#f8f1f1', 'sombre': '#26191d'},
 nav=[('prestations', 'Prestations'), ('equipe', 'L’équipe'), ('avis', 'Avis'), ('infos', 'Rendez-vous'), ('concept', 'Le concept')], cta=('Prendre rendez-vous', '#reserver'),
 photos={'hero': ('1633681926022-84c23e8cb2d6', 1920, None), 'salon': ('1560066984-138dadb4c035', 1100, 4/5),
  'e1': ('1494790108377-be9c29b29330', 600, 4/5), 'e2': ('1507003211169-0a1dd7228f2d', 600, 4/5), 'e3': ('1534528741775-53994a69daeb', 600, 4/5),
  'g1': ('1562322140-8baeececf3df', 1000, 1), 'g2': ('1580618672591-eb180b1a973f', 600, 1), 'g3': ('1522337360788-8b13dee7a37e', 600, 1), 'g4': ('1570172619644-dfd03ed5d881', 600, 1), 'g5': ('1487412947147-5cebf100ffc2', 600, 1)})
s['corps'] = f'''<section class="hero"><div class="wrap"><h1>Prenez le temps, on s'occupe du reste</h1><p>Coupe, couleur et soins dans un salon lumineux, avec des produits respectueux du cheveu et de l'environnement.</p>
<div class="cta"><a class="btn btn-a" href="#reserver">Prendre rendez-vous</a><a class="btn btn-l" href="#prestations">Voir les tarifs</a></div></div></section>
<section class="alt" id="prestations"><div class="wrap"><span class="sur">Prestations et tarifs</span><h2>Ce que nous faisons pour vous</h2>
{carte("s", [("Coupe", [("coupe-f", "Coupe femme", "Shampoing, coupe, brushing", "dès 85.–"), ("coupe-h", "Coupe homme", "Shampoing, coupe, coiffage", "dès 48.–"), ("enfant", "Coupe enfant", "Jusqu'à 12 ans", "dès 32.–"), ("brushing", "Brushing", "Cheveux courts à longs", "dès 45.–")]),
 ("Couleur", [("racines", "Couleur racines", "Avec brushing", "dès 95.–"), ("balayage", "Balayage", "Avec soin et brushing", "dès 150.–"), ("gloss", "Gloss", "Éclat et reflets", "dès 60.–")]),
 ("Soins & beauté", [("soin", "Soin profond", "Masque et massage du cuir chevelu", "35.–"), ("visage", "Soin du visage", "60 minutes", "110.–"), ("maquillage", "Maquillage", "Événement ou mariage", "dès 80.–")])])}</div></section>
<section id="equipe"><div class="wrap"><div class="deux"><div><span class="sur">Le salon</span><h2>Un lieu calme, une équipe attentive</h2><p class="lead">Chaque rendez-vous commence par un vrai diagnostic. On vous conseille, on vous écoute, et on vous dit honnêtement ce qui ira à vos cheveux.</p></div><img src="img/salon.webp" alt="Le salon" loading="lazy"></div>
<h3 style="margin-top:70px;font-size:1.8rem">L'équipe</h3><div class="grille" id="team" style="grid-template-columns:repeat(auto-fill,minmax(200px,1fr))">{tuiles([("sarah", "e1", "Sarah", "Fondatrice, coupe et couleur", ""), ("marco", "e2", "Marco", "Coupe homme et barbe", ""), ("ines", "e3", "Inès", "Soins et maquillage", "")])}</div></div></section>
<section class="alt" id="avis"><div class="wrap"><span class="sur">Avis (exemples)</span><h2>Ce que disent nos clientes et clients</h2><div class="cartes3">
<div class="bloc avis"><span class="etoiles">★★★★★</span><p>Enfin un salon qui écoute ! Le balayage est exactement ce que je voulais.</p><small>Exemple d'avis client</small></div>
<div class="bloc avis"><span class="etoiles">★★★★★</span><p>Accueil chaleureux, prise de rendez-vous en ligne très pratique.</p><small>Exemple d'avis client</small></div>
<div class="bloc avis"><span class="etoiles">★★★★★</span><p>Coupe nette et rapide à la pause de midi. Je reviens chaque mois.</p><small>Exemple d'avis client</small></div></div>
<div class="galerie"><img src="img/g1.webp" alt="Coiffeuse au travail" loading="lazy"><img src="img/g2.webp" alt="Brushing" loading="lazy"><img src="img/g3.webp" alt="Cheveux longs ondulés" loading="lazy"><img src="img/g4.webp" alt="Soin du visage" loading="lazy"><img src="img/g5.webp" alt="Maquillage" loading="lazy"></div></div></section>'''
s['fin'] = infos(s, [('Lundi', 'Fermé'), ('Mardi – vendredi', '9h–19h'), ('Samedi', '8h30–16h'), ('Dimanche', 'Fermé')], 'Prendre rendez-vous',
 '<label>Nom<input name="nom" required></label><label>Téléphone<input name="tel" type="tel"></label><label class="plein">Prestation<select><option>Coupe femme</option><option>Coupe homme</option><option>Couleur</option><option>Balayage</option><option>Soin</option></select></label><label>Date<input type="date"></label><label>Moment<select><option>Matin</option><option>Midi</option><option>Après-midi</option><option>Fin de journée</option></select></label>',
 'Demander un rendez-vous', 'Exemple : sur votre site, la demande arrive directement par e-mail ou SMS, ou dans votre agenda en ligne.')
s['actions_txt'] = [{'demande': 'Ajoute Léa à l’équipe, elle est coloriste'}, {'demande': 'Le balayage passe à 160.–'}, {'demande': 'On est fermés du 23 au 27 décembre, préviens les clients'}]
s['actions_js'] = '''{demande:"Ajoute Léa à l’équipe, elle est coloriste",reponse:"C'est fait ✅ Léa apparaît dans l'équipe. Envoyez-moi sa photo quand vous l'avez !",faire(){const d=document.createElement('div');d.className='tuile';d.innerHTML='<div style="aspect-ratio:4/5;background:linear-gradient(135deg,var(--acc2),var(--acc));display:flex;align-items:center;justify-content:center;color:#fff;font-size:3rem;font-family:var(--titre)">L</div><div class="tx"><b>Léa</b><span>Coloriste</span></div>';document.getElementById('team').append(d);return d}},
{demande:"Le balayage passe à 160.–",reponse:"Tarif mis à jour ✅ Balayage : dès 160.–",faire(){document.getElementById('t-s1').click();const p=document.getElementById('i-balayage');p.querySelector('.px').textContent='dès 160.–';return p}},
{demande:"On est fermés du 23 au 27 décembre, préviens les clients",reponse:"Bandeau ajouté ✅ Il s'affiche en haut du site.",faire(){const a=document.getElementById('annonce');a.textContent='Le salon sera fermé du 23 au 27 décembre. Belles fêtes !';a.classList.add('on');return a}}'''
SITES.append(s)

for site in SITES:
    photos(site['slug'], site['photos'])
    out = RACINE / f'exemple-{site["slug"]}' / 'index.html'; out.write_text(page(site), encoding='utf-8')
    print(out, out.stat().st_size // 1024, 'Ko')
