# Démos de prospection Opteamize

Chaque dossier `sites/<slug>/` est un site de démo servi sur `https://<slug>.opteamize.ch`
(wildcard DNS `*.opteamize.ch` déjà en place chez Infomaniak).

Ajouter une démo :
1. créer `sites/<slug>/index.html` (+ assets) ;
2. ajouter `https://<slug>.opteamize.ch` à la liste des domaines de l'app Coolify `opteamize-demos` ;
3. push sur `main` puis `POST /api/v1/deploy?uuid=<app>` ; le certificat Let's Encrypt est émis au déploiement.

Les démos sont en `noindex` : elles ne doivent pas concurrencer le vrai site du prospect dans Google.
