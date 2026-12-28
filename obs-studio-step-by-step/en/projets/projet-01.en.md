# Project 1: your first recorded demo

Chapter 3 of the book “OBS Studio — Step by Step”. Identifier: PRJ-01.

## What you need

- **Collection**: `collections/en/ch03-premier-enregistrement.json` (in OBS: “Step by Step — First recording”).
- **Profile**: `profils/en/PAP_Tutoriel_1080p30_x264` — Software demo, slideshow, calm screen capture (Windows, macOS, Linux).
- **Profile**: `profils/en/PAP_Tutoriel_1080p30_Apple` — Same use, with the Mac's hardware encoder: spares the processor (macOS).
- **Media**: `medias/CH03/demonstration.html`, `medias/CH03/voix-commentaire-60s.wav` (shared media archive).
- **Tool**: `scripts/verifier_enregistrement.py`.
- **Tool**: `scripts/fenetre_demonstration.py`.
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
- After the import: In “macOS Screen Capture”, choose the window of the demo page (medias/CH03/demonstration.html open in your browser).

## Checking

`python3 scripts/verifier_enregistrement.py YOUR-FILE.mov --resolution 1920x1080 --ips 30 --langue en`

## Answer key

`corriges/CH03/corriges-CH03.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed; HTML page checked automatically.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
