# Projet 10 : produire une émission complète

Chapitre 16 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-10.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch16-projet-10-emission.json` (fr « Pas à pas — Émission » ; en « Step by Step — Show » ; de « Schritt für Schritt — Sendung » ; es « Paso a paso — Programa » ; nl « Stap voor stap — Uitzending »).
- **Profil** : `profils/<langue>/PAP_Emission_4pistes_Apple` — Projet 10 : émission enregistrée sur quatre pistes (mélange, présentatrice, invité, musique) (macOS).
- **Profil** : `profils/<langue>/PAP_Emission_4pistes_x264` — Projet 10 sans encodeur matériel (Windows, macOS, Linux).
- **Profil** : `profils/<langue>/PAP_Direct_local_Apple` — Projet 8 : répétition d'un direct vers le serveur local du livre, 4 000 kbit/s, mode de sortie simple (macOS).
- **Profil** : `profils/<langue>/PAP_Direct_local_x264` — Même répétition sans encodeur matériel ; mode de sortie avancé, pour fixer une image clé toutes les 2 s (Windows, macOS, Linux).
- **Médias** : `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH05/diapo-1.png`, `medias/CH07/musique-fond-30s.wav`, `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH09/bandeau-nom.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH10/stinger-1s.webm`, `medias/CH13/bureau-studio.png`, `medias/CH13/decor-studio.png`, `medias/CH16/invite-60s.mp4`.
- **Outil** : `scripts/verifier_emission.py`.
- **Outil** : `automatisation/prj10_conducteur.py`.
- **Outil** : `automatisation/conducteur-emission.fr.json`.
- **Outil** : `serveur/mediamtx-livre.yml`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.
3. **Profil › Importer...** : choisissez le dossier du profil voulu dans `profils/<langue>/` (le profil x264 sur Windows et Linux).

## Vérifier

`python3 scripts/verifier_emission.py MON-EMISSION.mov --deroule deroule.json`

## Corrigé

`corriges/CH16/corriges-CH16.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi avec la collection française ; collections des autres langues chargées dans OBS. Diffusion vers le serveur local seulement. Les 12 points d'écoute et de regard de la grille sont à juger par vous.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
