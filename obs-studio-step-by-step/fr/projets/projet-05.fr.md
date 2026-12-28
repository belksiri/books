# Projet 5 : la voix et la musique sur des pistes séparées

Chapitre 8 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-05.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch08-reglages-video.json` (fr « Pas à pas — Réglages vidéo » ; en « Step by Step — Video settings » ; de « Schritt für Schritt — Videoeinstellungen » ; es « Paso a paso — Ajustes de vídeo » ; nl « Stap voor stap — Video-instellingen »).
- **Profil** : `profils/<langue>/PAP_Pistes_separees_x264` — Projet 5 : mélange, voix et musique sur trois pistes (Windows, macOS, Linux).
- **Médias** : `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH08/musique-demo-30s.wav`, `medias/CH08/voix-demo-30s.wav`.
- **Outil** : `scripts/verifier_pistes.py`.
- **Outil** : `scripts/verifier_enregistrement.py`.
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

`python3 scripts/verifier_pistes.py MON-FICHIER.mkv`

## Corrigé

`corriges/CH08/corriges-CH08.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi. Variante avec micro : essayée lors de la préparation du livre.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
