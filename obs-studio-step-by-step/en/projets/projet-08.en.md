# Project 8: a full local dress rehearsal of a live stream

Chapter 12 of the book “OBS Studio — Step by Step”. Identifier: PRJ-08.

## What you need

- **Collection**: `collections/en/ch12-projet-08-diffuser.json` (in OBS: “Step by Step — Broadcast”).
- **Profile**: `profils/en/PAP_Direct_local_Apple` — Project 8: rehearsal of a live stream to the book's local server, 4,000 kbit/s, Simple output mode (macOS).
- **Profile**: `profils/en/PAP_Direct_local_x264` — Same rehearsal without a hardware encoder; Advanced output mode, to set a keyframe every 2 s (Windows, macOS, Linux).
- **Media**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH08/musique-demo-30s.wav` (shared media archive).
- **Tool**: `serveur/mediamtx-livre.yml`.
- **Tool**: `scripts/horloge.py`.
- **Tool**: `scripts/verifier_direct.py`.
- **Tool**: `fiches/fiche-repetition-direct.en.md`.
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
- After the import: Start the clock (python3 scripts/horloge.py), then choose its window in “Clock”.
- After the import: Set up the streaming service yourself (chapter 12), or import the “Local live” profile: a collection never contains a key.

## Checking

`python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --debit 3400 4600 --langue en`

## Answer key

`corriges/CH12/corriges-CH12.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed, to the book's local server (no live stream to a platform).

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
