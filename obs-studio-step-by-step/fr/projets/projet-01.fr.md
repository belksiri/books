# Projet 1 : votre première démonstration enregistrée

Chapitre 3 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-01.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch03-premier-enregistrement.json` (fr « Pas à pas — Premier enregistrement » ; en « Step by Step — First recording » ; de « Schritt für Schritt — Erste Aufnahme » ; es « Paso a paso — Primera grabación » ; nl « Stap voor stap — Eerste opname »).
- **Profil** : `profils/<langue>/PAP_Tutoriel_1080p30_x264` — Démonstration logicielle, diaporama, capture d'écran calme (Windows, macOS, Linux).
- **Profil** : `profils/<langue>/PAP_Tutoriel_1080p30_Apple` — Même usage, encodeur matériel du Mac : processeur ménagé (macOS).
- **Médias** : `medias/CH03/demonstration.html`, `medias/CH03/voix-commentaire-60s.wav`.
- **Outil** : `scripts/verifier_enregistrement.py`.
- **Outil** : `scripts/fenetre_demonstration.py`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.
3. **Profil › Importer...** : choisissez le dossier du profil voulu dans `profils/<langue>/` (le profil x264 sur Windows et Linux).
- Après l'import : Dans « Capture d'écran macOS », choisissez la fenêtre de la page de démonstration (medias/CH03/demonstration.html ouverte dans votre navigateur).

## Vérifier

`python3 scripts/verifier_enregistrement.py MON-FICHIER.mov --resolution 1920x1080 --ips 30`

## Corrigé

`corriges/CH03/corriges-CH03.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi ; page HTML vérifiée automatiquement.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
