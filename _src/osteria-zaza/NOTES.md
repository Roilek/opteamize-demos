# Osteria Zaza — notes de démo (1er nov. 2026)

Source : https://osteriazaza.ch (WordPress **4.9.35**, thème maison `zaza-02`, plugin `home-popup`).
Scrape : home + 6 pages (aperitivi, antipastis, i-formagi, les-pates-pizzas, les-vins = Pizze, dolci),
style.css du thème, logo.svg, 12 photos (fichiers « Low-Quality-JPG-Osteria-ZAZA-Mars-2026-*.jpg » et 2F4A*.jpg,
originaux 1365×2048 à 2000×3000, servis sur le site en miniatures 200×300 étirées).

## Faiblesses du site actuel (arguments e-mail)
- WordPress 4.9.35 : branche sortie en 2017, plus de nouvelles fonctions depuis, maintenue a minima. `xmlrpc.php` et `wlwmanifest.xml` exposés.
- Photos pro de mars 2026 affichées en vignettes 200×300 agrandies : floues sur tout écran récent.
- Toute la carte est dans des pop-ups (plugin maison) : pas d'URL partageable par section, pas indexée proprement.
- Intro uniquement en italien, aucune version française ; `<meta description>` = « Osteria Zaza » (vide de sens), titre « Osteria Zaza » seul.
- Horaires illisibles (« lundi – dimanche Fermé » puis « mardi – samedi ») ; pas de bouton appel ni d'itinéraire Maps ; pas de bouton réserver.
- Mobile : grands blancs, texte minuscule ; page d'accueil = un canvas JS (createCanvasManager) pour afficher des images.
- Lien Instagram avec `?hl=en`.
- Note Elior lors de la vérification des 50 : « Urgent ».

## Démo
- Fidèle à l'identité : logo svg d'origine, indigo `#331868` du thème, police Times (le thème utilise `font-family: time`), fond papier, bleu nuit des banquettes pour la galerie.
- Une page, ancres : Aperitivi / Antipasti / Salumeria e Latteria / Primi & Secondi / Pizze / Dolci / Infos. Carte complète reprise à l'identique (noms, descriptions, prix).
- Citation italienne conservée + traduction française ajoutée. Horaires clarifiés. Boutons appel / itinéraire / e-mail. Pas de formulaire (GitHub Pages).
- Infos tierces (Gault&Millau : « Marco » aux cocktails) utilisées seulement pour la ligne « Les cocktails de Marco » : à retirer si non confirmé.
- Photos © Osteria Zaza, démo privée (noindex).
