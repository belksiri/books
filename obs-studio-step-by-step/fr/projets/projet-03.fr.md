# Projet 3 : une démonstration commentée de trois minutes

Chapitre 11 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-03.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch11-projet-03-tutoriel.json` (fr « Pas à pas — Tutoriel » ; en « Step by Step — Tutorial » ; de « Schritt für Schritt — Tutorial » ; es « Paso a paso — Tutorial » ; nl « Stap voor stap — Tutorial »).
- **Profil** : `profils/<langue>/PAP_Tutoriel_1080p30_x264` — Démonstration logicielle, diaporama, capture d'écran calme (Windows, macOS, Linux).
- **Profil** : `profils/<langue>/PAP_Tutoriel_1080p30_Apple` — Même usage, encodeur matériel du Mac : processeur ménagé (macOS).
- **Médias** : `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH04/logo-fictif.png`, `medias/CH05/intervenant-30s.mp4`, `medias/CH11/application-demo.html`, `medias/CH11/commentaire-3min.wav`.
- **Outil** : `scripts/application_demonstration.py`.
- **Outil** : `scripts/verifier_publication.py`.
- **Outil** : `fiches/liste-controle-publication.fr.md`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.
3. **Profil › Importer...** : choisissez le dossier du profil voulu dans `profils/<langue>/` (le profil x264 sur Windows et Linux).
- Après l'import : Lancez d'abord le calculateur (python3 scripts/application_demonstration.py), puis choisissez sa fenêtre dans « Capture de l'application ».

## Vérifier

`python3 scripts/verifier_publication.py MON-FICHIER.mp4 --duree 150 210 --chapitres-min 5`

## Corrigé

`corriges/CH11/corriges-CH11.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi pour l'enregistrement et pour le rechargement de la collection.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
