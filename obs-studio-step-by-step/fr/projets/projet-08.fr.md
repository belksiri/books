# Projet 8 : répétition générale d'un direct en local

Chapitre 12 du livre « OBS Studio — Pas à pas ». Identifiant : PRJ-08.

## Ce qu'il vous faut

- **Collection** : `collections/<langue>/ch12-projet-08-diffuser.json` (fr « Pas à pas — Diffuser » ; en « Step by Step — Broadcast » ; de « Schritt für Schritt — Senden » ; es « Paso a paso — Emitir » ; nl « Stap voor stap — Uitzenden »).
- **Profil** : `profils/<langue>/PAP_Direct_local_Apple` — Projet 8 : répétition d'un direct vers le serveur local du livre, 4 000 kbit/s, mode de sortie simple (macOS).
- **Profil** : `profils/<langue>/PAP_Direct_local_x264` — Même répétition sans encodeur matériel ; mode de sortie avancé, pour fixer une image clé toutes les 2 s (Windows, macOS, Linux).
- **Médias** : `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH08/musique-demo-30s.wav`.
- **Outil** : `serveur/mediamtx-livre.yml`.
- **Outil** : `scripts/horloge.py`.
- **Outil** : `scripts/verifier_direct.py`.
- **Outil** : `fiches/fiche-repetition-direct.fr.md`.
- **Police** : DejaVu Sans, si la collection contient des textes (voir `demarrage/GUIDE-DEBUTANT.fr.md`, étape 4).

## Démarrer

1. Préparez les collections pour votre ordinateur : `python3 scripts/installer_ressources.py --langue fr` (remplacez `fr` par votre langue) ;
   elles sont écrites dans `a-importer/collections/`.
   Sans Python : importez directement le fichier de `collections/<langue>/`, puis, dans la fenêtre « Fichiers manquants »,
   cliquez sur « Rechercher dans le dossier... » et choisissez le dossier `medias` (méthode C du guide de démarrage).
2. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier, puis « Importer ».
   Ouvrez ensuite la collection dans le menu **Collection de scènes**.
3. **Profil › Importer...** : choisissez le dossier du profil voulu dans `profils/<langue>/` (le profil x264 sur Windows et Linux).
- Après l'import : Lancez l'horloge (python3 scripts/horloge.py), puis choisissez sa fenêtre dans « Horloge ».
- Après l'import : Réglez le service de diffusion vous-même (chapitre 12), ou importez le profil « Direct local » : une collection ne contient jamais de clé.

## Vérifier

`python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --debit 3400 4600`

## Corrigé

`corriges/CH12/corriges-CH12.md` (licence CC BY 4.0). La collection fournie est aussi un corrigé : comparez-la à la vôtre.

## Essai

Essayé sous macOS : réussi, vers le serveur local du livre (aucun direct vers une plateforme).

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.
