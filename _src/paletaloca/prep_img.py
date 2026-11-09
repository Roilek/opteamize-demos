"""Prépare les images de la démo Paleta Loca depuis raw/img (originaux Wix)."""
from PIL import Image
from pathlib import Path
R = Path('raw/img'); O = Path('../../paletaloca/img'); O.mkdir(parents=True, exist_ok=True)
def f(pref):
    return next(R.glob(f'a22c9e_{pref}*'))
def save(pref, nom, maxw, maxh=None, q=80, crop=None):
    im = Image.open(f(pref)); im.seek(0); im = im.convert('RGBA')
    if crop: im = im.crop(crop(im))
    im.thumbnail((maxw, maxh or maxw * 3), Image.LANCZOS)
    if im.getchannel('A').getextrema()[0] == 255: im = im.convert('RGB')
    im.save(O / f'{nom}.webp', quality=q, method=6)
P = {'fraise': ('fcfc2545', 'c128193e'), 'chocolat-suisse': ('ca0aa3c4', '757410eb'), 'citron-vert': ('88ba2758', 'efbef8ca'),
     'mangue-passion': ('56630f55', '75ba6876'), 'hibiscus-framboise': ('6bfa91aa', '065524cc'), 'coco-chia': ('414f9615', 'c480d151'),
     'abricot-verveine': ('04e69199', '8c2ade01'), 'vanille': ('9f58ed5c', '7769b7fa'), 'kiwi': ('85071a2c', 'e538c2d8'),
     'pomme-gingembre': ('59ee7bd1', 'cc3941a2'), 'hop-suisse': ('bd1c19ad', '3a636b21')}
for k, (a, b) in P.items():
    save(a, f'paleta-{k}', 420, 560); save(b, f'pack-{k}', 300, 560)
sq = lambda im: ((0, (im.height - im.width) // 2, im.width, (im.height + im.width) // 2) if im.height > im.width else (0, 0, im.width, im.height))
for pref, nom in [('d76aa880', 'casquette-rouge'), ('ed7dec98', 'casquette-noire'), ('eb381aef', 'casquette-vintage'),
                  ('e1fd719a', 'sweat-paleta'), ('1eafe7ae', 't-shirt-paleta'), ('3a874439', 't-shirt-vintage')]:
    save(pref, f'merch-{nom}', 600, 600, crop=sq)
for pref, nom in [('fc399cb4', 'arnaud'), ('503d9051', 'benoit'), ('eedac0a7', 'bol'), ('97158427', 'main-fraise'), ('d8bf0a97', 'main-ananas'),
                  ('510c584f', 'don-efren'), ('c3516573', 'mixer'), ('000b4845', 'bac'), ('4e8005c9', 'trio'), ('63dd8812', 'trio-vert'),
                  ('c1cea0bf', 'atelier'), ('aaee782c', 'chariot'), ('1eade96f', 'bateau'), ('a0160d54', 'camion'), ('4fd27f42', 'suisse'),
                  ('523a526e', 'pin'), ('b189304b', 'agrume'), ('948859b0', 'fruit')]:
    im = Image.open(f(pref)).convert('RGBA'); bb = im.getbbox(); im = im.crop(bb) if bb else im
    im.thumbnail((520, 520), Image.LANCZOS); im.save(O / f'ill-{nom}.webp', quality=85, method=6)
save('5d521842', 'logo', 600); save('821b960f', 'logo-clair', 600)
save('758bfa3c', 'equipe', 1400, 1100, q=78); save('db2fe9b3', 'hero', 1600, 900, q=72); save('01705163', 'event', 1400, 800, q=75)
save('a2baf933', 'carte-cadeau', 700); save('26691c29', 'kraft', 900, q=60)
save('23ad6ff2', 'save-the-flavors', 900, q=78); save('ccc657c6', 'stf-photo', 700, 1050, q=75)
for pref, nom in [('32dcb583', 'manor'), ('ddb7d25c', 'coop'), ('dae2bba2', 'migros-online'), ('222d1ebf', 'farmy')]:
    im = Image.open(f(pref)).convert('RGBA'); im.thumbnail((360, 140), Image.LANCZOS); im.save(O / f'logo-{nom}.webp', quality=88, method=6)
print(sum(p.stat().st_size for p in O.iterdir()) // 1024, 'Ko,', len(list(O.iterdir())), 'fichiers')
