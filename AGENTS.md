# Instructions pour l'IA qui modifie ce dépôt

Ce dépôt contient toutes les **démos de prospection d'Opteamize** : des propositions de nouveau site
réalisées pour des commerces (restaurants, artisans, cabinets…), publiées sur `demo-opteamize.ch`.
La personne qui te parle est Elior (Opteamize) : elle veut ajuster une démo avant de la montrer à un
commerçant. Réponds simplement et en français.

## Structure

- Chaque dossier `<slug>/` est une démo, servie sur `https://demo-opteamize.ch/<slug>/` :
  `<slug>/index.html` (toute la page : textes, style dans `<style>`, scripts en bas) et `<slug>/img/`.
- Quand on te parle d'une démo, trouve son dossier dans la liste des fichiers (le slug ressemble au nom
  du commerce : `paletaloca`, `canard-pekinois`…). En cas de doute, demande lequel.
- `_src/<slug>/` : sources de génération (gabarit `template.html`, `gen.py`, données récupérées).
  **Modifie directement `<slug>/index.html`** : c'est la page publiée. Si `_src/<slug>/template.html`
  existe, reporte la même modification dans le gabarit pour qu'elle ne soit pas perdue si la démo est
  régénérée un jour.
- Certains dossiers ne contiennent qu'une redirection (démo sortie dans son propre dépôt :
  `mandarine`, `exemple-*`) : ne les modifie pas, signale-le.
- `index.html` à la racine redirige vers opteamize.ch ; `suivi.js` est le script de mesure d'audience
  commun à toutes les démos ; `contenu.json` sert à d'autres outils. N'y touche pas sans demande explicite.

## Règles pour chaque démo

- Garder en place, en haut de page, le bandeau jaune `.demo-banner` (« Proposition de nouveau site
  pour X, réalisée par Opteamize. Ceci est une démonstration, pas le site officiel. »).
- Garder `<meta name="robots" content="noindex, nofollow">` et les deux scripts de suivi
  (`stats.eliorpap.fr/script.js` et `/suivi.js`).
- Ne jamais inventer de faits sur le commerce (prix, horaires, adresse, histoire) : utiliser ce qui est
  dans la page ou ce qu'Elior te donne.
- Garder le style de la démo (couleurs et polices définies en haut du `<style>`).
- Images : texte `alt` descriptif et `loading="lazy"`.
- Ne pas toucher à `CNAME`, `robots.txt`, `.nojekyll`.

## Aperçu

Les modifications vont d'abord dans un aperçu. Le lien d'aperçu de la racine redirige vers
opteamize.ch : donne toujours le lien d'aperçu **du dossier de la démo** (`…/apercu/<…>/<slug>/`).
