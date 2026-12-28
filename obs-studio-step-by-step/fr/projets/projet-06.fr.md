# Projet 6 : un studio virtuel sans fond vert physique

Chapitre 13 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-06.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch13-projets-06-07-studio.json` (fr « Pas à pas — Studio » ; en « Step by Step — Studio » ; de « Schritt für Schritt — Studio » ; es « Paso a paso — Estudio » ; nl « Stap voor stap — Studio »).
- **Médias** : `medias/CH05/diapo-1.png`, `medias/CH09/bandeau-nom.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH13/bureau-studio.png`, `medias/CH13/decor-studio.png`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.
- Après l'import : Pour le projet 7 : démarrez la caméra virtuelle, puis choisissez « OBS Virtual Camera » dans la source « Retour ».

## Vérifier

Comparez vos deux plans à la figure 13.6 du livre ; ouvrez la collection fournie pour comparer.

## Corrigé

`corriges/CH13/corriges-CH13.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi avec la vidéo du compagnon ; la variante avec une webcam devant un fond vert est décrite d'après la documentation.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
