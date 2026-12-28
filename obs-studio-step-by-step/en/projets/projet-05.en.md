# Project 5: voice and music on separate tracks

Chapter 8 of the book “OBS Studio — Step by Step”. Identifier: PRJ-05.

## What you need

- **Collection**: `collections/en/ch08-reglages-video.json` (in OBS: “Step by Step — Video settings”).
- **Profile**: `profils/en/PAP_Pistes_separees_x264` — Project 5: mix, voice and music on three tracks (Windows, macOS, Linux).
- **Media**: `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH08/musique-demo-30s.wav`, `medias/CH08/voix-demo-30s.wav` (shared media archive).
- **Tool**: `scripts/verifier_pistes.py`.
- **Tool**: `scripts/verifier_enregistrement.py`.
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

## Checking

`python3 scripts/verifier_pistes.py YOUR-FILE.mkv --langue en`

## Answer key

`corriges/CH08/corriges-CH08.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed. Variant with a microphone: tried while preparing the book.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
