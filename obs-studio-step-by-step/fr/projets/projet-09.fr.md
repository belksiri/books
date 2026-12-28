# Projet 9 : un enregistrement automatisé avec rapport

Chapitre 14 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-09.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch14-projet-09-automatiser.json` (fr « Pas à pas — Automatiser » ; en « Step by Step — Automate » ; de « Schritt für Schritt — Automatisieren » ; es « Paso a paso — Automatizar » ; nl « Stap voor stap — Automatiseren »).
- **Médias** : `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH08/demo-ch08-1080p60-20s.mp4`.
- **Outil** : `automatisation/`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.

## Vérifier

`cd automatisation && python -m pytest tests -v   (OBS ouvert, serveur WebSocket actif)`

## Corrigé

`corriges/CH14/corriges-CH14.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi, dans les cinq langues.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
