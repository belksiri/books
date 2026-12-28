# Project 10: producing a complete show

Chapter 16 of the book “OBS Studio — Step by Step”. Identifier: PRJ-10.

## What you need

- **Collection**: `collections/en/ch16-projet-10-emission.json` (in OBS: “Step by Step — Show”).
- **Profile**: `profils/en/PAP_Emission_4pistes_Apple` — Project 10: show recorded on four tracks (mix, presenter, guest, music) (macOS).
- **Profile**: `profils/en/PAP_Emission_4pistes_x264` — Project 10 without a hardware encoder (Windows, macOS, Linux).
- **Profile**: `profils/en/PAP_Direct_local_Apple` — Project 8: rehearsal of a live stream to the book's local server, 4,000 kbit/s, Simple output mode (macOS).
- **Profile**: `profils/en/PAP_Direct_local_x264` — Same rehearsal without a hardware encoder; Advanced output mode, to set a keyframe every 2 s (Windows, macOS, Linux).
- **Media**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH05/diapo-1.png`, `medias/CH07/musique-fond-30s.wav`, `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH09/bandeau-nom.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH10/stinger-1s.webm`, `medias/CH13/bureau-studio.png`, `medias/CH13/decor-studio.png`, `medias/CH16/invite-60s.mp4` (shared media archive).
- **Tool**: `scripts/verifier_emission.py`.
- **Tool**: `automatisation/en/prj10_conducteur.py`.
- **Tool**: `automatisation/conducteur-emission.en.json`.
- **Tool**: `serveur/mediamtx-livre.yml`.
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

`python3 scripts/verifier_emission.py YOUR-SHOW.mov --deroule deroule.json --langue en`

## Answer key

`corriges/CH16/corriges-CH16.en.md` (CC BY 4.0 license). The collection provided is also an answer key: compare it with yours.

## Test

Tried on macOS: passed with the French collection; collections in the other languages loaded in OBS. Streamed to the local server only. The 12 listening and watching points of the checklist are for you to judge.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code.
