# Tag Match Basket

Application web pour taguer un match de basket depuis le banc ou sur la vidéo, analyser les 4 piliers de l'équipe et préparer la séance vidéo.
HTML/CSS/JS sans dépendance, hébergée sur GitHub Pages, installable sur iPad et iPhone (Partager → Sur l'écran d'accueil) et utilisable hors connexion.

- **Banc** : gros boutons par pilier, numéro du joueur, Top synchro, Fin / Début de quart-temps, Fin du match, compteur de fautes par joueur
- **Vidéo** : une vidéo ou les 4 fichiers de quarts-temps enchaînés comme un seul match, tagging sous le lecteur (clavier, voix), grand écran, calage des tags du banc sur la vidéo, clips filtrables, export CSV et ffmpeg
- **Stats** : les 4 piliers par match ou en cumul sur l'effectif, par joueur et par quart-temps
- **Rapport** : fiche équipe projetable (paliers colorés, points positifs et à corriger avec leurs clips, focus prochain match) et fiches joueurs ; lecteur de clips avec ralenti, arrêt sur image et dessin (déplacement, passe, dribble, écran)
- **Scouting** : boutons dédiés (leur attaque, leur défense, joueurs, issue), efficacité de leurs systèmes, consignes par joueur, planche demi-terrain animée
- **Réglages** : boutons, effectifs, paliers, sauvegarde complète

La vidéo reste sur l'appareil : elle n'est jamais envoyée. Les données sont enregistrées dans le navigateur. Pense à exporter régulièrement (Réglages → Sauvegarde complète).

## Mettre en ligne

1. Dépôt GitHub → Settings → Pages → Source : branche `main`, dossier `/ (root)`.
2. L'application est servie à `https://<compte>.github.io/tag-match-basket/`.

## Reprendre ses données de la version claude.ai

Dans la version claude.ai : Réglages → Sauvegarde complète → **Exporter toutes mes données**.
Dans cette version : Réglages → Sauvegarde complète → **Importer une sauvegarde complète**.
