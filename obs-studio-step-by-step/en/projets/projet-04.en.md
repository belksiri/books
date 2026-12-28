# Project 4: dress up an educational video

Chapter 9 of the book “OBS Studio — Step by Step”. Identifier: PRJ-04.

## What you need

- **Collection**: `collections/en/ch09-projet-04-composer.json` (in OBS: “Step by Step — Compose”).
- **Media**: `medias/CH09/bandeau-nom.png`, `medias/CH09/cadre-rond.png`, `medias/CH09/fond-cours.png`, `medias/CH09/image-cible-prj04.fr.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH09/intervenant-terne-30s.mp4`, `medias/CH09/lut-chaude.cube`, `medias/CH09/masque-rond.png` (shared media archive).
- **Tool**: `scripts/comparer_images.py`.
- **Font**: DejaVu Sans, if the collection contains text (see `demarrage/GUIDE-DEBUTANT.en.md`, step 4).

## Getting started

1. Unzip the shared media archive `obs-studio-pas-a-pas-medias-communs.zip` into the companion folder: it creates the `medias` folder.
2. Prepare the collections for your computer: `python3 scripts/installer_ressources.py --langue en`;
   they are written to `a-importer/collections/`.
   Without Python: import the file from `collections/en/` directly, then, in the “Missing Files” window,
   click “Search Directory...” and choose the `medias` folder (method C in the beginner's guide).
3. In OBS: **Scene Collection › Import...**, “Browse” button, choose the file, then “Import”.
   Then open the collection from the **Scene Collection** menu.

## Checking

`python3 scripts/comparer_images.py YOUR-IMAGE.png medias/CH09/image-cible-prj04.fr.png --langue en`

## Answer key

`corriges/CH09/corriges-CH09.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed, the picture being taken with the output's screenshot function, equivalent to the “Screenshot (Preview)” menu.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
