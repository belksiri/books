# Project 2: a presentation in four scenes

Chapter 4 of the book “OBS Studio — Step by Step”. Identifier: PRJ-02.

## What you need

- **Collection**: `collections/en/ch04-projet-02-construire.json` (in OBS: “Step by Step — Build”).
- **Media**: `medias/CH03/demonstration.html`, `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH04/image-cible-grille.fr.png`, `medias/CH04/image-cible.fr.json`, `medias/CH04/image-cible.fr.png`, `medias/CH04/logo-fictif.png`, `medias/CH05/intervenant-30s.mp4` (shared media archive).
- **Font**: DejaVu Sans, if the collection contains text (see `demarrage/GUIDE-DEBUTANT.en.md`, step 4).

## Getting started

1. Unzip the shared media archive `obs-studio-pas-a-pas-medias-communs.zip` into the companion folder: it creates the `medias` folder.
2. Prepare the collections for your computer: `python3 scripts/installer_ressources.py --langue en`;
   they are written to `a-importer/collections/`.
   Without Python: import the file from `collections/en/` directly, then, in the “Missing Files” window,
   click “Search Directory...” and choose the `medias` folder (method C in the beginner's guide).
3. In OBS: **Scene Collection › Import...**, “Browse” button, choose the file, then “Import”.
   Then open the collection from the **Scene Collection** menu.
- After the import: In “Demo capture”, choose the window of the demo page.

## Checking

Compare your four scenes with Figure 4.11 in the book; open the collection provided to compare.

## Answer key

`corriges/CH04/corriges-CH04.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
