# Compagnon du livre « OBS Studio — Pas à pas »

Ressources des exercices et des dix projets du livre de LHAS BØTI (Édition Belksiri) : médias de démonstration, collections de scènes, profils, vérificateurs et corrigés. Ce livre n'est ni affilié au projet OBS Studio ni approuvé par lui.

- **Version de référence :** OBS Studio 33.0.3. Les versions voisines fonctionnent probablement ; les différences signalées sont suivies dans `mises-a-jour/`.
- **Systèmes :** les vérifications pratiques ont été réalisées sous macOS (Apple Silicon) avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS (voir `documentation/COMPATIBILITE.md`).
- **Première fois ?** Suivez le guide pas à pas : [`demarrage/GUIDE-DEBUTANT.fr.md`](demarrage/GUIDE-DEBUTANT.fr.md).

## Ce que contient ce dossier

| Dossier | Contenu |
|---|---|
| `demarrage/` | Guide du débutant : obtenir, décompresser, installer, importer, vérifier |
| `collections/<langue>/` | Les 12 collections de scènes des exercices et des projets, dans chaque langue (`fr`, `en`, `de`, `es`, `nl`) |
| `profils/<langue>/` | 9 profils d'enregistrement et de direct : variantes x264 (tous systèmes) et Apple (Mac seulement) |
| `medias/CHnn/` | Médias de démonstration, rangés par chapitre : vidéos, voix de synthèse, musiques, images, pages web ; chaque dossier a son manifeste d'empreintes |
| `exercices/` | Tableau des 26 exercices : critère de réussite, ressources, corrigé, résultat de l'essai |
| `corriges/CHnn/` | Corrigés des exercices et des projets, chapitre par chapitre ; scripts corrigés du chapitre 14 |
| `projets/` | Une fiche par projet : ressources, démarrage, vérification, corrigé, résultat de l'essai |
| `scripts/` | Outils en Python 3, sans bibliothèque à installer : préparation des ressources, vérificateurs, mesure du son, horloge, calculateur |
| `automatisation/` | Programmes qui pilotent OBS par WebSocket (chapitre 14), projet 9 et ses tests, conducteur de l'émission (chapitre 16) |
| `scripts-obs/` | Script intégré `journal_scenes`, en Lua et en Python (chapitre 14) |
| `serveur/` | Réglages du serveur de diffusion local du chapitre 12 et son mode d'emploi |
| `fiches/` | Fiches à imprimer : relevé d'installation, liste de contrôle avant publication, répétition d'un direct, mémento du livre |
| `mises-a-jour/` | Ce qui change avec les nouvelles versions d'OBS, et l'errata du livre |
| `documentation/` | Organisation du compagnon, compatibilité, profils, inventaire des médias, manifeste de tous les fichiers |
| `modeles/`, `chaines/` | Sources des collections et des profils (pour les régénérer ; inutile pour suivre le livre) |
| `LICENSES/` | Textes complets des licences MIT, CC0 1.0 et CC BY 4.0 |

## Prérequis

- **OBS Studio 33.0.3**.
- **La police DejaVu Sans**, avant d'importer une collection (voir plus bas).
- **Python 3.9 ou plus récent**, sans bibliothèque supplémentaire, pour `scripts/` (seuls les générateurs de médias, facultatifs, demandent Pillow). Python est **facultatif** pour importer les collections (méthodes B et C du guide).
- **FFmpeg** (`ffmpeg` et `ffprobe`) pour les vérificateurs d'enregistrement et la mesure du son.
- Pour `automatisation/` (chapitres 14 et 16) seulement : Python 3.11 ou plus récent et la bibliothèque `websockets` (licence BSD-3-Clause ; essayée en version 17.4), installée dans un environnement virtuel.

## Démarrage rapide

```bash
cd obs-studio-pas-a-pas-compagnon
python3 scripts/installer_ressources.py --langue fr        # ou en, de, es, nl
```

Le script **ne modifie pas OBS** : il écrit les collections et les profils dans `a-importer/`, avec le chemin des médias de *votre* ordinateur. Vous les importez ensuite vous-même :

- une collection : menu **Collection de scènes › Importer...**, bouton « Parcourir... », un fichier de `a-importer/collections/`, puis « Importer » ;
- un profil : menu **Profil › Importer...**, puis un dossier de `a-importer/profils/`.

Ne déplacez plus le dossier du compagnon ensuite : les collections pointent vers ses médias. Si vous le déplacez, relancez le script et importez de nouveau. Sans Python, deux autres méthodes sont décrites dans le guide du débutant.

## Les collections

| Fichier (dans `collections/<langue>/`) | Chapitre | Nom en français dans OBS |
|---|---|---|
| `ch03-premier-enregistrement.json` | 3 | Pas à pas — Premier enregistrement |
| `ch04-projet-02-construire.json` | 4 (projet 2) | Pas à pas — Construire |
| `ch08-reglages-video.json` | 8 (projet 5) | Pas à pas — Réglages vidéo |
| `ch09-projet-04-composer.json` | 9 (projet 4) | Pas à pas — Composer |
| `ch10-exercice-10-1-realiser.json` | 10 (exercice 10.1) | Pas à pas — Réaliser |
| `ch11-projet-03-tutoriel.json` | 11 (projet 3) | Pas à pas — Tutoriel |
| `ch12-projet-08-diffuser.json` | 12 (projet 8) | Pas à pas — Diffuser |
| `ch13-projets-06-07-studio.json` | 13 (projets 6 et 7) | Pas à pas — Studio |
| `ch14-projet-09-automatiser.json` | 14 (projet 9) | Pas à pas — Automatiser |
| `ch15-exercice-15-1-a-reparer.json` | 15 (exercice 15.1) | Pas à pas — À réparer |
| `ch15-exercice-15-1-corrige.json` | 15 (corrigé de l'exercice 15.1) | Pas à pas — Réparée |
| `ch16-projet-10-emission.json` | 16 (projet 10) | Pas à pas — Émission |

Chaque nom est unique, dans chaque langue. D'après le code d'OBS 33.0.3, l'importateur ne remplace jamais une collection existante : si le nom est déjà pris, il en choisit un autre pour la nouvelle.

Après l'import, quelques sources demandent un choix que le fichier ne peut pas faire pour vous (une fenêtre de votre écran, la caméra virtuelle) : la fiche du projet le dit (`projets/projet-NN.fr.md`). Les captures de fenêtre utilisent la source « Capture d'écran macOS » : sous Windows et Linux, elle n'existe pas et reste vide ; remplacez-la par la capture de fenêtre de votre système.

## Les profils

| Dossier (dans `profils/<langue>/`) | Systèmes | Usage |
|---|---|---|
| `PAP_Tutoriel_1080p30_x264` | Windows, macOS, Linux | Démonstration logicielle, diaporama (chapitres 3, 8, 11) |
| `PAP_Tutoriel_1080p30_Apple` | macOS | Même usage, encodeur matériel du Mac |
| `PAP_Mouvement_1080p60_x264` | Windows, macOS, Linux | Mouvement rapide, 60 images par seconde |
| `PAP_Mouvement_1080p60_Apple` | macOS | Même usage, encodeur matériel du Mac |
| `PAP_Pistes_separees_x264` | Windows, macOS, Linux | Projet 5 : voix et musique sur trois pistes (chapitre 8) |
| `PAP_Emission_4pistes_x264` | Windows, macOS, Linux | Projet 10 : enregistrement sur quatre pistes (chapitre 16) |
| `PAP_Emission_4pistes_Apple` | macOS | Même usage, encodeur matériel du Mac |
| `PAP_Direct_local_x264` | Windows, macOS, Linux | Direct vers le serveur local (chapitres 12 et 16) |
| `PAP_Direct_local_Apple` | macOS | Même usage, encodeur matériel du Mac |

Ce sont des **points de départ mesurés**, pas des réglages universels : vérifiez toujours le premier fichier enregistré. Le détail de chaque profil (encodeur, débit, format, pistes, matériel) est dans `documentation/PROFILS.fr.md`. Aucun profil ne contient de dossier d'enregistrement : OBS utilise le sien (Vidéos ou Movies), sauf si vous lancez `installer_ressources.py --enregistrements DOSSIER`. Aucun ne contient de vraie clé de diffusion : les profils « Direct local » visent seulement le serveur local du livre, avec la clé fictive `livre-obs-test`.

## Police des collections : DejaVu Sans

Les textes des collections (titres, bandeaux, compte à rebours) utilisent la police libre **DejaVu Sans**, styles Book et Bold. **Installez-la avant d'importer une collection.** Dans notre essai sous macOS, OBS n'affiche rien du tout pour une police absente : les titres resteraient vides.

- **Où la trouver :** dans le dossier `polices/` de ce compagnon (`DejaVuSans.ttf` et `DejaVuSans-Bold.ttf`, version 2.34, avec leur licence). Elle est aussi publiée par le projet DejaVu : <https://dejavu-fonts.github.io>.
- **macOS :** double-cliquez sur chaque fichier `.ttf`, puis cliquez sur « Installer » dans le Livre des polices. Relancez OBS.
- **Windows** : clic droit sur chaque fichier `.ttf` › « Installer ». Relancez OBS.
- **Linux** : DejaVu Sans est livrée avec la plupart des distributions (par exemple le paquet `fonts-dejavu-core` de Debian et Ubuntu). Sinon, copiez les fichiers dans `~/.local/share/fonts`. Relancez OBS.
- **Vérifier :** importez la collection du projet 2 ; le titre « Atelier du jeudi » doit s'afficher.

La police est distribuée sous la licence Bitstream Vera, avec les ajouts Arev ; les modifications du projet DejaVu sont dans le domaine public. Les essais du livre ont été faits avec la version 2.34 ; le site du projet publie la version 2.37. Les fichiers fournis dans `polices/` sont ceux de la version 2.34, inchangés, accompagnés de leur notice de licence (`polices/LICENSE-DejaVu.txt`), qui doit les suivre dans toute copie.

## Les outils, chapitre par chapitre

Toutes les commandes se lancent depuis la racine du compagnon. Remplacez `MON-FICHIER` par le nom de votre enregistrement. Chaque vérificateur affiche « RÉUSSI » ou explique ce qui manque ; code de retour 0 si le contrôle est réussi, 1 sinon. `--help` affiche le mode d'emploi de chaque script.

| Chapitre | Commande |
|---|---|
| 3 | `python3 scripts/verifier_enregistrement.py MON-FICHIER.mov --duree-min 55` |
| 3 | `python3 scripts/fenetre_demonstration.py` (la liste de tâches à capturer, dans une petite fenêtre ; sinon ouvrez `medias/CH03/demonstration.html`) |
| 6, 7 | `python3 scripts/mesurer_niveaux.py MON-FICHIER.mov --crete-max -6` (crête, sonie, bruit de fond) |
| 6 | `python3 scripts/mesurer_decalage.py MON-FICHIER.mov` (clap : décalage son − image) |
| 8 | `python3 scripts/verifier_enregistrement.py MON-FICHIER.mkv --resolution 1920x1080 --ips 30` |
| 8 | `python3 scripts/verifier_pistes.py MON-FICHIER.mkv` (projet 5 : trois pistes distinctes) |
| 9 | `python3 scripts/comparer_images.py MON-IMAGE.png medias/CH09/image-cible-prj04.fr.png` (projet 4) |
| 10 | `python3 scripts/verifier_sequence.py MON-FICHIER --ordre 1 3 2 5 4` (exercice 10.1) |
| 11 | `python3 scripts/application_demonstration.py --position 960x600+200+150` (le calculateur à capturer) |
| 11 | `python3 scripts/verifier_publication.py MON-FICHIER.mp4 --duree 150 210 --chapitres-min 5` (projet 3) |
| 12 | `python3 scripts/horloge.py` (l'horloge à capturer) |
| 12 | `python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --definition 1920x1080 --ips 30 --debit 3500 4500` (projet 8) |
| 15 | `python3 scripts/lire_journal.py` ; `python3 scripts/lire_journal.py FICHIER.txt --anonymiser copie.txt` |
| 15 | `python3 scripts/verifier_collection.py COLLECTION.json` (chemins absolus, fichiers manquants, périphériques, types inconnus) |
| 16 | `python3 scripts/verifier_emission.py MON-EMISSION.mov --deroule deroule.json` (projet 10) |

**Le serveur local (chapitre 12) :** voir [`serveur/LISEZMOI-SERVEUR.fr.md`](serveur/LISEZMOI-SERVEUR.fr.md). MediaMTX n'est pas fourni : vous le téléchargez depuis sa page officielle.

**Automatiser (chapitre 14) :** activez le serveur WebSocket d'OBS **avec l'authentification**, puis, dans le dossier `automatisation/` :

```bash
python3 -m venv .venv && source .venv/bin/activate && python -m pip install websockets
read -s OBS_WS_PASSWORD        # collez le mot de passe (rien ne s'affiche), Entrée
export OBS_WS_PASSWORD
python ex01_verifier.py
```

Le mot de passe n'est écrit dans aucun fichier. Par défaut, les programmes se connectent à `localhost`, port `4455` ; les variables `OBS_WS_HOST` et `OBS_WS_PORT` changent ces valeurs (voir `commun.py`). Désactivez le serveur WebSocket après usage. Projet 9 : complétez `prj09_enregistrement.py`, puis `python -m pytest tests -v` (OBS ouvert, serveur actif). Projet 10 (facultatif) : `python prj10_conducteur.py conducteur-emission.fr.json deroule.json`, avec `--diffuser` pour le direct vers le serveur local.

## Régénérer les médias (facultatif)

Les médias sont fournis. Les scripts `scripts/generer_medias_*.py` les recréent ; la plupart sont identiques au manifeste (empreinte SHA-256). Les vidéos ne le sont pas toujours : le fond animé de FFmpeg (`gradients`) varie d'une exécution à l'autre. Les mesures du livre portent sur les fichiers fournis. Ces scripts demandent FFmpeg et la bibliothèque Pillow. `generer_medias_ch08.py` utilise la police DejaVu Sans : indiquez son dossier dans la variable `DEJAVU_DIR` (par défaut, celui de TinyTeX sous macOS).

## Sécurité et vie privée

- Aucun script de `scripts/` n'ouvre de port réseau ni ne lit de mot de passe. Les programmes d'`automatisation/` se connectent au serveur WebSocket d'OBS et lisent son mot de passe dans la variable `OBS_WS_PASSWORD`, jamais dans un fichier.
- Le serveur WebSocket d'OBS écoute sur toutes les interfaces de l'ordinateur : gardez l'authentification, n'ouvrez pas son port sur Internet, et désactivez-le après usage.
- Les collections ne contiennent aucun chemin personnel ; les profils, aucune clé de diffusion réelle. N'en ajoutez jamais dans un fichier que vous partagez.
- Avant de partager un journal d'OBS, faites-en une copie anonymisée (`lire_journal.py --anonymiser`) et relisez-la.

## Licences

Voir [LICENCES.md](LICENCES.md) : MIT pour les scripts, CC0 1.0 pour les médias originaux et les fichiers de configuration, CC BY 4.0 pour les corrigés et les fiches. Textes complets dans `LICENSES/`.

## Mises à jour et erreurs

Les changements d'OBS après la version 33.0.3 et les corrections du livre sont dans [`mises-a-jour/`](mises-a-jour/).
