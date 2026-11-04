# CILV · cilv.ch · Avenue Georgette 3, 1001 Lausanne

Source : appli Nuxt (Bootstrap-Vue), ~87 routes, dont une majorité « Page réservée aux membres » (horaires des offices, jeunesse détaillée, cours, associations…).
Contenu public récupéré le 4 nov. 2026 dans `content-cilv.json` (texte par page, images Cloudinary, PDF). E-mails décodés depuis la protection Cloudflare (data-cfemail).
Photos : Cloudinary de la CILV (synagogue 800 px, façade 1920 px, mikvé, portraits président / rabbin, livre historique).
Agenda : l'API `cilvcalendargenerator.vischel.com/wp-json/CILV/v1/events/` ne renvoie que des titres (pas de dates) ; CORS ouvert, donc chargée en direct dans la démo, avec une liste figée du 4 nov. en secours.
Rien d'inventé : textes repris et raccourcis ; seuls ajouts de liens externes connus (cicad.ch, swissjews.ch) pour CICAD / FSCI cités sur leur page « Liens utiles ».
Pas de photo du Centre communautaire sur le site : carte avec en-tête typographique.
Hooks : site en anglais par défaut dans l'état Nuxt (language:"en"), page d'accueil « Item 1 of 0 » (carrousel d'événements vide en rendu serveur), « Politique générale » vide, « Grande Synanogue », « Qui somme-nous? », page « les bons plans » en 404, l'essentiel derrière un login.

## 4 nov. 2026 : passage en multi-pages
Elior trouvait la page unique trop chargée : reprise de l'architecture de cilv.ch (menus La CILV / Horaires / Vie juive / Restaurant / Jeunesse, mêmes sous-rubriques dans le même ordre). Rubriques réservées aux membres sur cilv.ch → cadenas + page `espace-membres/`.
Générateur : `python3 _src/cilv/gen.py` (depuis la racine), CSS commun `base.css` + extra → `cilv/style.css`. Ancienne version page unique gardée dans `ancienne-page-unique.html`.
