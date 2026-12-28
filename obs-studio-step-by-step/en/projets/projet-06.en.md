# Project 6: a virtual studio without a physical green screen

Chapter 13 of the book “OBS Studio — Step by Step”. Identifier: PRJ-06.

## What you need

- **Collection**: `collections/en/ch13-projets-06-07-studio.json` (in OBS: “Step by Step — Studio”).
- **Media**: `medias/CH05/diapo-1.png`, `medias/CH09/bandeau-nom.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH13/bureau-studio.png`, `medias/CH13/decor-studio.png` (shared media archive).
- **Font**: DejaVu Sans, if the collection contains text (see `demarrage/GUIDE-DEBUTANT.en.md`, step 4).

## Getting started

1. Unzip the shared media archive `obs-studio-pas-a-pas-medias-communs.zip` into the companion folder: it creates the `medias` folder.
2. Prepare the collections for your computer: `python3 scripts/installer_ressources.py --langue en`;
   they are written to `a-importer/collections/`.
   Without Python: import the file from `collections/en/` directly, then, in the “Missing Files” window,
   click “Search Directory...” and choose the `medias` folder (method C in the beginner's guide).
3. In OBS: **Scene Collection › Import...**, “Browse” button, choose the file, then “Import”.
   Then open the collection from the **Scene Collection** menu.
- After the import: For Project 7: start the virtual camera, then choose “OBS Virtual Camera” in the “Return” source.

## Checking

Compare your two shots with Figure 13.6 in the book; open the collection provided to compare.

## Answer key

`corriges/CH13/corriges-CH13.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed with the companion video; the variant with a webcam in front of a green screen is described from the documentation.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
