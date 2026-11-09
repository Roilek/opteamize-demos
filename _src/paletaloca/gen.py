#!/usr/bin/env python3
"""Démo Paleta Loca : remplit template.html -> ../../paletaloca/index.html
Données : points-de-vente.json (collection Wix « partenaires »), produits ci-dessous (fiches produit du site)."""
import json, html
from pathlib import Path
H = Path(__file__).resolve().parent
e = html.escape
PALETAS = [  # (slug, nom, catégorie, prix, badge, description)
    ('mangue-passion', 'Mangue-Passion', 'classique', '3.50', '', ''),
    ('hibiscus-framboise', 'Hibiscus-Framboise', 'classique', '3.50', '', ''),
    ('citron-vert', 'Citron vert', 'classique', '3.50', '', ''),
    ('kiwi', 'Kiwi', 'classique', '3.50', '', ''),
    ('fraise', 'Fraise', 'classique', '3.50', '', "80 g. Des fraises bio de Pomy, à 30 km de l'atelier. Pas d'arôme, pas de colorant."),
    ('abricot-verveine', 'Abricot-Verveine', 'classique', '3.50', '', ''),
    ('pomme-gingembre', 'Pomme-Gingembre', 'classique', '3.50', '', ''),
    ('chocolat-suisse', 'Chocolat Suisse', 'cremeuse', '4.00', '', ''),
    ('coco-chia', 'Coco-Chia', 'cremeuse', '4.00', '', ''),
    ('vanille', 'Vanille', 'cremeuse', '4.00', '', ''),
    ('hop-suisse', 'Hop Suisse', 'limitee', '5.00', 'Édition limitée', ''),
]
FONDS = {'mangue-passion': '#fde7b0', 'hibiscus-framboise': '#f7c9d2', 'citron-vert': '#e3f0c6', 'kiwi': '#dcebc0', 'fraise': '#f9cfcf',
         'abricot-verveine': '#fbdcb8', 'pomme-gingembre': '#efe6c4', 'chocolat-suisse': '#e6d2c2', 'coco-chia': '#ece6dc', 'vanille': '#f5ecd2', 'hop-suisse': '#f6c9c9'}
MERCH = [('t-shirt-vintage', 'T-shirt vintage', '40.–'), ('casquette-vintage', 'Casquette vintage', '30.–'), ('casquette-rouge', 'Casquette rouge', '30.–'),
         ('casquette-noire', 'Casquette noire', '20.–'), ('sweat-paleta', 'Sweat Paleta', '30.–'), ('t-shirt-paleta', 'T-shirt Paleta', '25.–')]
CANTONS = {'VD': 'Vaud', 'GE': 'Genève', 'ZH': 'Zurich', 'VS': 'Valais', 'NE': 'Neuchâtel', 'FR': 'Fribourg', 'BE': 'Berne', 'BS': 'Bâle', 'LU': 'Lucerne', 'JU': 'Jura'}

pal = ''.join(f'''<button class="paleta" type="button" data-cat="{c}" aria-label="{e(n)}, {p} CHF">{f'<span class="badge">{e(b)}</span>' if b else ''}
<div class="vis" style="background:{FONDS[s]}"><img class="nue" src="img/paleta-{s}.webp" alt="Paleta {e(n)}" width="174" height="230" loading="lazy"><img class="pack" src="img/pack-{s}.webp" alt="" width="123" height="230" loading="lazy"></div>
<h3>{e(n)}</h3><div class="prix">CHF {p}</div>{f'<p class="desc">{e(d)}</p>' if d else ''}</button>''' for s, n, c, p, b, d in PALETAS)
merch = ''.join(f'''<div class="article"><img src="img/merch-{s}.webp" alt="{e(n)}" loading="lazy" width="600" height="600"><div><b>{e(n)}</b><span>CHF {p}</span></div></div>''' for s, n, p in MERCH)
pdv = [p for p in json.load(open(H / 'points-de-vente.json')) if 'Paris' not in p['adresse']]
from collections import Counter
cnt = Counter(p['canton'] for p in pdv)
pdv.sort(key=lambda p: (-cnt[p['canton']], p['canton'], p['nom'].lower()))
filtres = f'<button class="filtre" aria-pressed="true" data-ct="tout">Toute la Suisse<b>{len(pdv)}</b></button>' + ''.join(
    f'<button class="filtre" aria-pressed="false" data-ct="{k}">{CANTONS.get(k, k)}<b>{v}</b></button>' for k, v in cnt.most_common())
defile = ''.join(f'{m}<span>•</span>' for m in ['Bio', 'Véganes', 'Sans additif', 'Sans lactose', 'Sans gluten', 'Fabriquées à la main', 'Peu sucrées'] * 4)
t = (H / 'template.html').read_text(encoding='utf-8')
for k, v in {'__PALETAS__': pal, '__MERCH__': merch, '__FILTRES__': filtres, '__DEFILE__': defile,
             '__NB_PDV__': str(len(pdv) // 10 * 10), '__PDV_JSON__': json.dumps(pdv, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')}.items():
    assert k in t, k; t = t.replace(k, v)
out = H.parents[1] / 'paletaloca' / 'index.html'
out.write_text(t, encoding='utf-8'); print(out, len(t) // 1024, 'Ko,', len(pdv), 'points de vente')
