#!/usr/bin/env python3
"""Démo Mandarine & Co : template.html -> ../../mandarine/index.html (contenus repris de mandarineandco.ch et du catalogue mobilier PDF)."""
import json, html
from pathlib import Path
H = Path(__file__).resolve().parent; e = html.escape
CARTES = [('entreprise', "Événements d'entreprise", "Inauguration, anniversaire d'entreprise, lancement de produit, soirée de gala, portes ouvertes, teambuilding.", '#entreprise'),
 ('seminaire', 'Séminaires', "Rassembler, annoncer, intégrer : des lieux inédits et des activités adaptées, grâce à notre connaissance du terrain valaisan.", '#contact'),
 ('conference', 'Conférences', "Le lieu adapté à votre audience, la communication, la décoration et les jeux de lumière pour porter votre message.", '#contact'),
 ('grand-public', 'Manifestations grand public', "Un seul contact pour coordonner les prestataires, une stratégie de communication et des animations qui créent l'émotion.", '#communication'),
 ('stand', 'Stands & expositions', "Réalisation de votre stand, aménagement de l'espace et concept d'animation pour attirer un maximum de visiteurs.", '#contact'),
 ('prive', 'Événements privés', "Mariage, anniversaire, fête : du lieu parfait aux invitations et au choix des prestataires.", '#contact')]
ICONES = [('budget', 'Budget'), ('lieu', 'Lieu'), ('communication', 'Communication'), ('mobilier', 'Mobilier'), ('lumieres', 'Lumières'),
 ('decoration', 'Décoration'), ('musique', 'Musique'), ('traiteur', 'Traiteur'), ('animation', 'Animation'), ('photos', 'Photos'),
 ('transport', 'Transport'), ('personnel', 'Personnel'), ('accueil', 'Accueil'), ('fleuriste', 'Fleuriste'), ('logistique', 'Logistique')]
MOB = [  # id, nom, catégorie, prix CHF, au mètre, description (fiches produit / catalogue)
 ('table-haute', 'Table haute', 'tables', 20, False, 'Acier alu & inox, plateau Ø 60 cm, hauteur 113 cm'),
 ('housse', 'Housse de table haute', 'textiles', 10, False, 'Noire ou blanche, pour plateau Ø 60 cm, nettoyage inclus'),
 ('table-basse', 'Table basse', 'tables', 15, False, 'Blanche, plateau démontable'),
 ('fauteuil-blanc', 'Fauteuil blanc', 'assises', 25, False, 'Blanc brillant, empilable, 74 × 92 × 71 cm'),
 ('chaise-longue', 'Chaise longue', 'assises', 10, False, 'Tissu 100 % polyester, pliable'),
 ('tapis-rouge', 'Tapis rouge', 'guidage', 20, True, 'Largeur 2 m, épaisseur 2 cm, autres coloris sur demande'),
 ('potelet', 'Potelet', 'guidage', 20, False, 'Acier inox, pour cordon d’env. 150 cm'),
 ('cordons', 'Cordon', 'guidage', 10, False, 'Velours rouge ou noir, mousqueton inox, 150 cm'),
 ('porte-cintres', 'Porte-cintres', 'accessoires', 25, False, 'Penderie pour vestiaire'),
 ('cintre', 'Cintre en bois', 'accessoires', 0.40, False, ''),
 ('coussin', "Coussin et ciseau d'inauguration", 'accessoires', 25, False, ''),
 ('urne', 'Urne pour concours', 'accessoires', 20, False, 'Transparente, avec clé, 30 × 30 × 30 cm'),
 ('nappe-carreaux', 'Nappe à carreaux', 'textiles', 10, False, 'Rouge et blanche, carrée 160 cm'),
 ('vase-carre', 'Vase carré', 'deco', 3, False, 'Transparent, 10 × 10 cm'),
 ('vase-bleu', 'Vase bleu / porte-bougie', 'deco', 1.50, False, 'En vase ou en bougeoir'),
 ('lampe-nomade', 'Lampe nomade', 'luminaires', 7, False, '3 niveaux d’intensité'),
 ('lampe-solaire', 'Lampe solaire', 'luminaires', 10, False, 'LED décorative'),
 ('boule-disco', 'Boule disco', 'luminaires', 10, False, 'Diamètre 20 cm')]
CATS = [('tout', 'Tout'), ('tables', 'Tables'), ('assises', 'Assises'), ('guidage', 'Guidage & sécurité'), ('textiles', 'Housses & textiles'),
 ('luminaires', 'Luminaires'), ('deco', 'Décoration'), ('accessoires', 'Accessoires')]
ALT_G = ['Spectacle aérien sous chapiteau', 'Table de gala illuminée', 'Concert dans une salle sombre', 'Bâtiment éclairé en rose', 'Grande salle dressée en rouge',
 'Dégustation en plein air', 'Halle industrielle aménagée', 'Projection sur une façade', 'Banquet dans une halle', 'Soirée de gala en lumière violette',
 'Démonstration de flyboard', 'Show de wakeboard sur un lac', 'Spectacle sur scène', 'Hall vitré éclairé en vert', 'Décor sur le thème américain',
 'Lounge lumineux', 'Jeux en plein air', 'Repas sous une halle en bois']
chf = lambda p: f'{p:.2f}'.replace('.00', '.–')
cartes = ''.join(f'<a class="carte" href="{h}"><div class="ph"><img src="img/cat-{k}.webp" alt="" loading="lazy" width="900" height="675"></div><div class="tx"><h3>{e(t)}</h3><p>{e(d)}</p><span class="lien">En savoir plus →</span></div></a>' for k, t, d, h in CARTES)
icones = ''.join(f'<div class="ic"><img src="img/ic-{k}.webp" alt="" loading="lazy" width="64" height="64">{e(n)}</div>' for k, n in ICONES)
filtres = ''.join(f'<button class="filtre" type="button" aria-pressed="{str(k == "tout").lower()}" data-cat="{k}">{e(n)}</button>' for k, n in CATS)
mob = ''.join(f'''<div class="mob" data-id="{i}" data-cat="{c}"><img src="img/m-{i}.webp" alt="" loading="lazy" width="400" height="400"><b>{e(n)}</b><small>{e(d)}</small>
<div class="bas"><span class="px">CHF {chf(p)}{' / m' if u else ''}</span><div class="qte"><button type="button" data-d="-1" aria-label="Retirer : {e(n)}">−</button><output aria-live="polite">0</output><button type="button" data-d="1" aria-label="Ajouter : {e(n)}">+</button></div></div></div>''' for i, n, c, p, u, d in MOB)
galerie = ''.join(f'<button type="button" aria-label="Agrandir : {e(a)}"><img src="img/g{i+1:02d}.webp" alt="{e(a)}" loading="lazy"></button>' for i, a in enumerate(ALT_G))
lat, lon = 46.2351726, 7.3596124
rep = {'__CARTES__': cartes, '__ICONES__': icones, '__FILTRES__': filtres, '__MOBILIER__': mob, '__GALERIE__': galerie,
 '__BBOX__': f'{lon-.008:.5f},{lat-.004:.5f},{lon+.008:.5f},{lat+.004:.5f}', '__MARKER__': f'{lat},{lon}',
 '__MOB_JSON__': json.dumps([{'id': i, 'nom': n, 'prix': p, 'unite': 'mètres' if u else ''} for i, n, c, p, u, d in MOB], ensure_ascii=False)}
t = (H / 'template.html').read_text(encoding='utf-8')
for k, v in rep.items():
    assert k in t, k; t = t.replace(k, v)
out = H.parents[1] / 'mandarine' / 'index.html'; out.write_text(t, encoding='utf-8'); print(out, len(t) // 1024, 'Ko')
