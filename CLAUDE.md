# Tag Match Basket — guide pour Claude Code

Outil de Yohann, coach U15 (basket, NMU15 Élite). Il tague les matchs depuis le banc (tablette ou téléphone) ou sur la vidéo, puis prépare la séance vidéo du jeudi. L'interface est entièrement en français ; réponds-lui en français, simplement, sans jargon technique.

## Architecture

- **Un seul fichier applicatif : `index.html`** (HTML + CSS + JS, sans dépendance ni build). Le garder ainsi.
- PWA : `manifest.webmanifest`, `sw.js` (réseau d'abord pour la page, cache pour le reste), icônes. **Incrémenter `CACHE` dans `sw.js` à chaque mise en ligne**, sinon les iPad gardent l'ancienne version.
- Hébergement : GitHub Pages (branche `main`, racine). `.nojekyll` présent.
- Le même `index.html` tourne aussi comme artifact claude.ai. `STANDALONE` (pas de `window.claude.use`) choisit le mode :
  - claude.ai : `claude.use("db")` (sync entre appareils), `"downloads"`, `"dictation"`, `"user"`.
  - autonome (GitHub Pages) : localStorage seul, téléchargement par `<a download>`, voix via `webkitSpeechRecognition` (adaptateur `webSpeech()` qui imite l'interface `dictation`).
  - Tout nouveau code doit marcher dans les deux modes (tester `downloads`, `db`, `dict` avant usage).

## Sections du script (repères `/* ---------- nom ---------- */`)

stockage · synchronisation · configuration des boutons · tags · rendu · navigation · actions banc · tagging vidéo · tagging à la voix · vidéo · exports · réglages · rapport · dessin sur la vidéo · scouting · planche demi-terrain · plein écran vidéo · sauvegarde complète · plusieurs fichiers vidéo · démarrage

## Plusieurs fichiers vidéo (un par quart-temps)

- `PL` (playlist) : `files`, `urls`, `durs`, `offs` (début de chaque fichier sur la ligne de temps globale), `idx` (fichier affiché).
- `currentTime` et `duration` de l'élément `#vid` sont redéfinis **sur l'instance** pour parler en temps global : tout le reste du code (tags, clips, calage, rapport, dessin) ignore qu'il y a plusieurs fichiers. Le changement de fichier se fait dans `plSwitch`, l'enchaînement automatique sur `ended`.
- Pendant un changement de fichier, `PL.switching` est vrai : les écouteurs `loadedmetadata` doivent l'ignorer.
- Option « Chaque fichier = un quart-temps » (`PL.asQ`) : la période d'un tag posé sur la vidéo vient du fichier (`plQuarter()`).
- L'ordre des fichiers est retenu par match (`m.vfiles`) : les temps des tags dépendent de cet ordre et des durées, il faut recharger les mêmes fichiers.
- La barre de lecture native affiche le temps du fichier courant, pas le temps global.

## Modèle de données (localStorage `tagmatch.v1`)

```
S = { matches: {id: Match}, cur: id, cfg: { text, scoutText, teams[], targets, updated } }
Match = { id, name, team, scout?, created, updated, period, pausedAt?, pauseMs?, between?, ended?, lastV?, vfiles?, tags[], report? }
Tag = { id, t (ms, horloge du match), q (QT1…QT4, Prol.), cat, label, k (code stats), p (n° joueur), n (note),
        pre, post (s de clip), sync? (top synchro / repère), mark? (repère Fin QT / Fin du match),
        a? + v (point de calage : tag posé à v secondes dans la vidéo), src:"v" + v (tag posé directement sur la vidéo), draw? {at, shapes[]} }
```

- Position vidéo d'un tag : `vtime(m, tag)` = `tag.v` si `src:"v"`, sinon dernier point de calage (`a`) antérieur + écart d'horloge.
- Boutons : une ligne `Famille | Libellé | s avant | s après | code`. L'ordre des familles fixe les couleurs (et, en scouting : attaque, défense, joueurs, issue).
- Codes stats : PD, PB, RO, RD, RC, LF+, LF-, 2+, 2-, 3+, 3-, STOP, INT (compte aussi comme stop), E1, E2, E3, FC, FE (compte aussi comme faute commise), FPR ; scouting : OK, KO (issue liée à la situation qui précède, dans les 30 s).
- Ajouter un bouton par défaut : l'ajouter **en fin de liste** et prévoir la migration au démarrage (comme FPR/FC/FE), pour ne pas décaler les lettres clavier (`KEYS`).
- `rep(m)` = `m.report` (points pos/neg, focus, pl par joueur, score, sp/keys/plays en scouting). Chemins édités via `data-rpath`.

## Règles de travail

- Ne jamais casser les données existantes : toute nouvelle structure doit avoir une valeur par défaut et une migration douce.
- Pas de bibliothèque externe sans raison forte ; polices Google déjà chargées.
- Les écrans sont utilisés au bord du terrain : gros boutons, gros textes, confirmation (double appui) pour les suppressions.
- Vérifier après chaque modification : `node --check` sur le script extrait, puis le test de fumée.

## Tester

```
python3 -c "import re;s=open('index.html').read();open('/tmp/a.js','w').write(re.search(r'<script>(.*)</script>',s,re.S).group(1))" && node --check /tmp/a.js
python3 tests/smoke.py    # nécessite : pip install playwright && playwright install chromium
```
