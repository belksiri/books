# Chapitre 14 — Corrigés

Corrigés des exercices 14.1 et 14.2 et du projet 9 (« Extensions et automatisation avec WebSocket et Python »). Textes sous licence CC BY 4.0 ; scripts sous licence MIT (en-tête de chaque fichier). Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, obs-websocket 5.7.6, Python 3.12, websockets 17.4.

Mot de passe du serveur WebSocket : jamais dans un fichier. Les scripts le lisent dans la variable `OBS_WS_PASSWORD` (section 14.4).

---

## Exercice 14.1 — Évaluer une extension avant de l'installer

Grille remplie pour Advanced Scene Switcher, **sans l'installer**. Pages consultées le 25/12/2026. Une grille est datée : refaites-la avant toute installation.

| Critère | Ce qu'on a relevé | Source | Signal d'alerte ? |
|---|---|---|---|
| Source | Page de ressources du forum d'OBS (`obsproject.com/forum/resources/advanced-scene-switcher.395/`) et dépôt de l'auteur (`github.com/WarmUpTill/SceneSwitcher`), liés entre eux | forum, dépôt | non |
| Licence | GPL-2.0 (fichier `LICENSE` du dépôt) | dépôt | non |
| Maintenance | Version 1.37.2 du 1er novembre 2026, marquée « Latest » | page des versions, forum | non |
| Compatibilité | Version minimale d'OBS : 31.1.1. Paquet macOS « universal » (Apple Silicon et Intel). Windows x64 : installeur ; archives séparées pour OBS 32 et antérieur. Linux x86_64 : Ubuntu 24.04 et 26.04, ou Flatpak | page des versions, forum, wiki « Installation » | non, pour OBS 33.0.3 sous macOS |
| Désinstallation | Aucune procédure publiée : ni le README, ni le wiki « Installation », ni l'accueil du wiki | README, wiki | **oui, léger** |

**Conclusion :** installable sur la configuration du livre, à une condition. Avant d'installer, notez l'emplacement où l'installeur `.pkg` dépose l'extension. Sous macOS, c'est le dossier des extensions de la section 14.2. Supprimer ce dossier désinstalle l'extension. Faites-le OBS fermé, puis relancez OBS en mode sans échec pour vérifier qu'il démarre sans elle.

**Ce que le corrigé ne dit pas :** l'extension n'a pas été installée. Son fonctionnement, son effet sur les performances et la qualité de ses traductions ne sont connus que par sa documentation.

**Variantes acceptées :** toute extension, si chaque ligne porte une information datée et sa source. « Attendre » est une bonne conclusion, par exemple si la dernière version a plus d'un an, ou si votre version d'OBS n'est pas annoncée.

---

## Exercice 14.2 — Surveiller un enregistrement

**Corrigé :** `corriges/CH14/exr1402_surveiller.py` (28 lignes, licence MIT). Le principe :

1. `GetRecordStatus` : sans enregistrement en cours, le programme écrit « Aucun enregistrement en cours. » et rend la main (code 1).
2. Il garde les compteurs de `GetStats` au lancement.
3. Toutes les 5 s, il affiche `outputTimecode` et les images perdues **depuis le lancement**, au rendu et à l'encodage, par différence avec les compteurs de départ.
4. Il s'arrête quand `outputActive` passe à faux, en écrivant « Enregistrement arrêté. ».

**Essai de l'auteur (RÉUSSI) :**

```
00:00:00  rendu 0  encodage 0
00:00:05  rendu 0  encodage 0
00:00:10  rendu 0  encodage 0
Enregistrement arrêté.
```

Sans enregistrement en cours, le programme a écrit « Aucun enregistrement en cours. » sur la sortie d'erreur, avec le code de sortie 1.

| Constat | Cause probable | Correction |
|---|---|---|
| Les compteurs affichent des milliers d'images dès le départ | Valeurs totales depuis le lancement d'OBS | Retranchez les valeurs relevées au lancement du programme |
| Le programme ne s'arrête jamais | Il ne relit pas `outputActive` | Relisez `GetRecordStatus` à chaque tour |
| « Connexion refusée » | Variable `OBS_WS_PASSWORD` absente | `read -s` puis `export` dans le même Terminal |

---

## Projet 9 — Un enregistrement automatisé avec rapport

**Corrigé :** `corriges/CH14/prj09_enregistrement.py`. Le script du lecteur, `automatisation/prj09_enregistrement.py`, porte trois lignes « À COMPLÉTER ».

**Contrôle de l'auteur (T-PRJ09, RÉUSSI) :** la collection « Pas à pas — Automatiser » a été chargée dans chacune des cinq langues du compagnon, avec l'interface d'OBS dans la même langue. `python -m pytest tests -v` a donné « 3 passed » dans chaque langue, et la durée du rapport était comprise entre 28,03 et 28,08 s.

Un extrait de rapport et la sortie de `verifier_rapport.py` figurent au chapitre (section 14.8). Le rapport ne contient jamais le chemin complet de la vidéo.

**Script du lecteur lancé sans être complété** (même essai, en français) : le programme s'est arrêté au bout de 38 s, avec le code de sortie 1 et le message « L'enregistrement n'a pas changé d'état à temps. ». Cinq secondes plus tard, aucun enregistrement n'était actif : le filet de sécurité a joué son rôle. Ce message vient de la ligne « À COMPLÉTER (3) » : sans `StopRecord`, l'enregistrement ne s'arrête pas, et le programme l'arrête lui-même avant de sortir.
