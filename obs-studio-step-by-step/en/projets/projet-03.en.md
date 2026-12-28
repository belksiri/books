# Project 3: a three-minute narrated demo

Chapter 11 of the book “OBS Studio — Step by Step”. Identifier: PRJ-03.

## What you need

- **Collection**: `collections/en/ch11-projet-03-tutoriel.json` (in OBS: “Step by Step — Tutorial”).
- **Profile**: `profils/en/PAP_Tutoriel_1080p30_x264` — Software demo, slideshow, calm screen capture (Windows, macOS, Linux).
- **Profile**: `profils/en/PAP_Tutoriel_1080p30_Apple` — Same use, with the Mac's hardware encoder: spares the processor (macOS).
- **Media**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH04/logo-fictif.png`, `medias/CH05/intervenant-30s.mp4`, `medias/CH11/application-demo.html`, `medias/CH11/commentaire-3min.wav` (shared media archive).
- **Tool**: `scripts/application_demonstration.py`.
- **Tool**: `scripts/verifier_publication.py`.
- **Tool**: `fiches/liste-controle-publication.en.md`.
- **Font**: DejaVu Sans, if the collection contains text (see `demarrage/GUIDE-DEBUTANT.en.md`, step 4).

## Getting started

1. Unzip the shared media archive `obs-studio-pas-a-pas-medias-communs.zip` into the companion folder: it creates the `medias` folder.
2. Prepare the collections for your computer: `python3 scripts/installer_ressources.py --langue en`;
   they are written to `a-importer/collections/`.
   Without Python: import the file from `collections/en/` directly, then, in the “Missing Files” window,
   click “Search Directory...” and choose the `medias` folder (method C in the beginner's guide).
3. In OBS: **Scene Collection › Import...**, “Browse” button, choose the file, then “Import”.
   Then open the collection from the **Scene Collection** menu.
4. **Profile › Import...**: choose the folder of the profile you want in `profils/en/` (the x264 profile on Windows and Linux).
- After the import: Start the calculator first (python3 scripts/application_demonstration.py), then choose its window in “Application capture”.

## Checking

`python3 scripts/verifier_publication.py YOUR-FILE.mp4 --duree 150 210 --chapitres-min 5 --langue en`

## Answer key

`corriges/CH11/corriges-CH11.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed for the recording and for reloading the collection.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
