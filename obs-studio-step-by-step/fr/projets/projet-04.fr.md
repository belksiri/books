# Projet 4 : habiller une vidéo pédagogique

Chapitre 9 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-04.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch09-projet-04-composer.json` (fr « Pas à pas — Composer » ; en « Step by Step — Compose » ; de « Schritt für Schritt — Komponieren » ; es « Paso a paso — Componer » ; nl « Stap voor stap — Componeren »).
- **Médias** : `medias/CH09/bandeau-nom.png`, `medias/CH09/cadre-rond.png`, `medias/CH09/fond-cours.png`, `medias/CH09/image-cible-prj04.fr.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH09/intervenant-terne-30s.mp4`, `medias/CH09/lut-chaude.cube`, `medias/CH09/masque-rond.png`.
- **Outil** : `scripts/comparer_images.py`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.

## Vérifier

`python3 scripts/comparer_images.py MON-IMAGE.png medias/CH09/image-cible-prj04.fr.png`

## Corrigé

`corriges/CH09/corriges-CH09.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi, l'image étant prise par la fonction de capture de la sortie, équivalente au menu « Capture d'écran (aperçu) ».

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
