#!/usr/bin/env python3
"""Images de la démo Mandarine & Co : raw/img*/ -> ../../mandarine/img/*.webp"""
from PIL import Image
from pathlib import Path
import glob
H = Path(__file__).resolve().parent; OUT = H.parents[1] / 'mandarine' / 'img'; OUT.mkdir(parents=True, exist_ok=True)
def src(k): return Image.open(glob.glob(str(H / 'raw' / 'img*' / f'*{k}*'))[0])
def save(k, nom, w, q=78, ratio=None, fond=None):
    im = src(k)
    if fond: im = im.convert('RGBA'); b = Image.new('RGB', im.size, fond); b.paste(im, mask=im.split()[3]); im = b
    im = im.convert('RGB')
    if ratio:
        W, Hh = im.size; r = W / Hh
        if r > ratio: nw = int(Hh * ratio); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, Hh))
        else: nh = int(W / ratio); im = im.crop((0, (Hh - nh) // 2, W, (Hh - nh) // 2 + nh))
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / f'{nom}.webp', quality=q, method=6)
PHOTOS = {'hero': ('bfdf6c72', 1920, None), 'cat-entreprise': ('897f6946', 900, 4/3), 'cat-seminaire': ('4d497abe', 900, 4/3),
 'cat-conference': ('825ecb2e', 900, 4/3), 'cat-grand-public': ('8c61fa49', 900, 4/3), 'cat-stand': ('68ef7295', 900, 4/3),
 'cat-prive': ('859889f2', 900, 4/3), 'f-inauguration': ('4dd779b6', 1000, 3/2), 'f-anniversaire': ('1026deaf', 1000, 3/2),
 'f-lancement': ('c04b52a9', 1000, 3/2), 'communication': ('ec56deea', 1100, 3/2), 'selfie-1': ('28d209b8', 1100, 3/2),
 'selfie-2': ('8804e749', 800, None), 'selfie-box': ('cd2f7494', 600, None), 'r-taycan': ('c04b52a9', 900, 4/3),
 'r-patouch': ('5d11c4ff', 900, 4/3), 'r-eau': ('60ff0661', 900, 4/3), 'r-privee': ('51c86b3e', 900, 4/3),
 'florence': ('f5a92e6b', 900, 4/5), 'intro': ('08c10511', 1100, 4/5)}
for n, (k, w, r) in PHOTOS.items(): save(k, n, w, ratio=r)
for i, k in enumerate(['13d9da64', '388d03ea', '365881d9', '093e8e92', '21723295', '31ec6513', '539ee8b1', '38c3b74b', 'a0ea0055',
                       'b54bcba5', 'bb4e62c5', 'b41bacf4', 'dc243a13', '50406e06', '112260e3', 'c959e75a', 'f9a30128', 'dd1d2122']):
    save(k, f'g{i+1:02d}', 900)
ICONES = {'budget': 'a22702d4', 'lieu': '0a646f07', 'communication': 'd918e093', 'mobilier': '90b729a6', 'lumieres': '12b04180',
 'decoration': 'e8c1d794', 'musique': '2825f71f', 'traiteur': '910d9181', 'animation': '1e81eece', 'photos': '8031ed17',
 'transport': 'b7b29d24', 'personnel': '3c4eb325', 'accueil': '49ab65ca', 'fleuriste': 'f88c685b', 'logistique': 'f2413015'}
for n, k in ICONES.items():
    im = src(k).convert('RGBA'); b = Image.new('RGB', im.size, 'white'); b.paste(im, mask=im.split()[3]); bb = Image.eval(b.convert('L'), lambda v: 255 if v < 230 else 0).getbbox(); b = b.crop(bb); s = max(b.size) + 16; c = Image.new('RGB', (s, s), 'white'); c.paste(b, ((s - b.width) // 2, (s - b.height) // 2)); c = c.resize((168, 168), Image.LANCZOS); L = c.convert('L'); c = Image.composite(Image.new('RGB', c.size, (224, 106, 16)), Image.new('RGB', c.size, 'white'), L.point(lambda v: min(255, int((255 - v) * 2.2)))); c.save(OUT / f'ic-{n}.webp', quality=88, method=6)
MOB = {'fauteuil-blanc': 'f6ae5609', 'chaise-longue': '5daa509d', 'table-haute': 'db23256b', 'housse': '53c92c2a', 'table-basse': 'a6fdd912',
 'cordons': 'ce2715e8', 'potelet': 'ebc38a6f', 'porte-cintres': 'e3667c8b', 'cintre': 'd36a41b5', 'tapis-rouge': '1903294b',
 'coussin': '1f3e4957', 'nappe-carreaux': 'abc1d86f', 'vase-carre': '211e7dab', 'vase-bleu': 'e7fe77cd', 'urne': '8e15bb32',
 'lampe-nomade': 'ffdb531c', 'lampe-solaire': 'ba14cfa3', 'boule-disco': '77380f36'}
for n, k in MOB.items():
    im = src(k).convert('RGBA'); b = Image.new('RGB', im.size, 'white'); b.paste(im, mask=im.split()[3])
    W, Hh = b.size; s = max(W, Hh); c = Image.new('RGB', (s, s), 'white'); c.paste(b, ((s - W) // 2, (s - Hh) // 2))
    c.resize((400, 400), Image.LANCZOS).save(OUT / f'm-{n}.webp', quality=80, method=6)
# logo : rogner, version claire (gris -> blanc, fond transparent)
lg = src('78c7b654').convert('RGB'); px = lg.load(); W, Hh = lg.size
bb = Image.eval(lg.convert('L'), lambda v: 255 if v < 235 else 0).getbbox(); lg = lg.crop((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 10))
lg.thumbnail((400, 400)); lg.save(OUT / 'logo.webp', quality=90)
cl = Image.new('RGBA', lg.size); p, q = lg.load(), cl.load()
for x in range(lg.width):
    for y in range(lg.height):
        r, g, b = p[x, y]; mx, mn = max(r, g, b), min(r, g, b)
        if mx - mn > 40: q[x, y] = (r, g, b, 255)
        else: q[x, y] = (255, 255, 255, max(0, min(255, int((245 - mx) * 255 / 140))))
cl.save(OUT / 'logo-clair.webp', quality=90)
fav = src('78c7b654').convert('RGB'); fav = fav.crop((0, 0, fav.width, int(fav.height * .45))); bb = Image.eval(fav.convert('L'), lambda v: 255 if v < 235 else 0).getbbox()
fav.crop(bb).resize((96, 64)).save(OUT / 'favicon.png')
print(len(list(OUT.iterdir())), 'fichiers')
