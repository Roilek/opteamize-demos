# Démos de prospection Opteamize

Hébergé sur GitHub Pages, domaine `demo-opteamize.ch` (fichier `CNAME`). La racine redirige vers opteamize.ch.
Chaque dossier `<slug>/` est une démo servie sur `https://demo-opteamize.ch/<slug>/`.

Ajouter une démo : créer `<slug>/index.html` (+ `img/`), push sur `main`. GitHub publie en une minute.
Les sources de génération (gabarit, données récupérées, générateur) sont dans `_src/<slug>/`,
dossier ignoré par la publication. Régénérer : `python3 _src/<slug>/gen.py` depuis la racine.

Toutes les démos sont en `noindex` (meta + robots.txt) : elles ne doivent pas concurrencer le vrai site du prospect dans Google.
