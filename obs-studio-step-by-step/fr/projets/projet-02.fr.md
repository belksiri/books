# Projet 2 : une présentation en quatre scènes

Chapitre 4 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-02.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch04-projet-02-construire.json` (fr « Pas à pas — Construire » ; en « Step by Step — Build » ; de « Schritt für Schritt — Aufbauen » ; es « Paso a paso — Construir » ; nl « Stap voor stap — Bouwen »).
- **Médias** : `medias/CH03/demonstration.html`, `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH04/image-cible-grille.fr.png`, `medias/CH04/image-cible.fr.json`, `medias/CH04/image-cible.fr.png`, `medias/CH04/logo-fictif.png`, `medias/CH05/intervenant-30s.mp4`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.
- Après l'import : Dans « Capture de la démo », choisissez la fenêtre de la page de démonstration.

## Vérifier

Comparez vos quatre scènes à la figure 4.11 du livre ; ouvrez la collection fournie pour comparer.

## Corrigé

`corriges/CH04/corriges-CH04.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
