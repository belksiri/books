# Project 9: an automated recording with a report

Chapter 14 of the book “OBS Studio — Step by Step”. Identifier: PRJ-09.

## What you need

- **Collection**: `collections/en/ch14-projet-09-automatiser.json` (in OBS: “Step by Step — Automate”).
- **Media**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH08/demo-ch08-1080p60-20s.mp4` (shared media archive).
- **Tool**: `automatisation/`.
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

`cd automatisation/en && PRJ09_CONDUCTEUR=../conducteur.en.json python -m pytest ../tests -v   (OBS open, WebSocket server enabled)`

## Answer key

`corriges/CH14/corriges-CH14.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed, in all five languages.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
