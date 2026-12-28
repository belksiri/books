# Companion files for “OBS Studio — Step by Step”

Resources for the exercises and the ten projects in the book by LHAS BØTI (Édition Belksiri): demo media, scene collections, profiles, checker scripts and answer keys. This book is neither affiliated with nor endorsed by the OBS Studio project.

- **Reference version:** OBS Studio 33.0.3. Nearby versions will probably work; any reported differences are tracked in `mises-a-jour/`.
- **Systems:** the hands-on checks were carried out on macOS (Apple silicon) with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code (see `documentation/COMPATIBILITE.en.md`).
- **First time?** Follow the step-by-step guide: [`demarrage/GUIDE-DEBUTANT.en.md`](demarrage/GUIDE-DEBUTANT.en.md).

| Langue · Language | Commencer ici · Start here |
|---|---|
| English | This file, then [demarrage/GUIDE-DEBUTANT.en.md](demarrage/GUIDE-DEBUTANT.en.md) |
| Français | Compagnon en français (`obs-studio-pas-a-pas-compagnon.zip`) : fichier LISEZMOI.md, puis demarrage/GUIDE-DEBUTANT.fr.md |
| Deutsch | Begleitmaterial auf Deutsch (`obs-studio-schritt-fuer-schritt-begleitmaterial-de.zip`): Datei LIESMICH.md, dann demarrage/GUIDE-DEBUTANT.de.md |
| Español | Las guías están por ahora en francés. Las colecciones y los perfiles en español están en el compañero en francés (`obs-studio-pas-a-pas-compagnon.zip`), carpetas collections/es/ y profils/es/. |
| Nederlands | De handleidingen zijn voorlopig in het Frans. Scèneverzamelingen en profielen in het Nederlands staan in de Franse uitgave (`obs-studio-pas-a-pas-compagnon.zip`), mappen collections/nl/ en profils/nl/ (nog niet nagekeken). |

## What this folder contains

| Folder | Contents |
|---|---|
| `demarrage/` | Beginner's guide: download, unzip, install, import, check |
| `collections/en/` | The 12 scene collections for the exercises and projects, in English (the other languages are in the other editions of the companion files) |
| `profils/en/` | 9 recording and streaming profiles: x264 variants (all systems) and Apple variants (Mac only) |
| `medias/CHnn/` | Demo media, sorted by chapter: videos, synthetic voices, music, images, web pages; each folder has its own checksum manifest. They come in a separate archive shared by every language, `obs-studio-pas-a-pas-medias-communs.zip`: unzip it into this folder |
| `exercices/` | Table of the 26 exercises: success criterion, resources, answer key, test result |
| `corriges/CHnn/` | Answer keys for the exercises and projects, chapter by chapter (`corriges-CHnn.en.md`); solution scripts for Chapter 14 (`corriges/CH14/en/`) |
| `projets/` | One sheet per project: resources, getting started, checking, answer key, test result |
| `scripts/` | Python 3 tools, with no library to install: resource preparation, checker scripts, audio measurement, clock, calculator |
| `automatisation/` | Programs that control OBS over WebSocket (Chapter 14), Project 9 and its tests, the run sheet for the show (Chapter 16); the English versions of the programs are in `automatisation/en/` |
| `scripts-obs/` | The `journal_scenes` built-in script, in Lua and in Python (Chapter 14); English version in `scripts-obs/en/` |
| `serveur/` | Settings for the local streaming server in Chapter 12, with its instructions (in French) |
| `fiches/` | Printable sheets: installation record, pre-publication checklist, live-stream rehearsal sheet, the book's quick reference |
| `mises-a-jour/` | What changes with new versions of OBS, and the book's errata |
| `documentation/` | How the companion files are organized, compatibility, profiles, media inventory, manifest of every file |
| `modeles/`, `chaines/` | Sources of the collections and profiles (to regenerate them; not needed to follow the book) |
| `LICENSES/` | Full texts of the MIT, CC0 1.0 and CC BY 4.0 licenses |

## Prerequisites

- **OBS Studio 33.0.3**.
- **The DejaVu Sans font**, before you import a collection (see below).
- **Python 3.9 or later**, with no extra library, for `scripts/` (only the optional media generators need Pillow). Python is **optional** for importing the collections (methods B and C in the guide).
- **FFmpeg** (`ffmpeg` and `ffprobe`) for the recording checkers and the audio measurements.
- For `automatisation/` only (Chapters 14 and 16): Python 3.11 or later and the `websockets` library (BSD-3-Clause license; tried with version 17.4), installed in a virtual environment.

## Quick start

First unzip the shared media archive, `obs-studio-pas-a-pas-medias-communs.zip`, into this folder: it creates the `medias` folder.

```bash
cd obs-studio-step-by-step-companion-en
python3 scripts/installer_ressources.py --langue en
```

The script **does not modify OBS**: it writes the collections and profiles to `a-importer/`, with the media path of *your* computer. You then import them yourself:

- a collection: **Scene Collection › Import...** menu, “Browse...” button, a file from `a-importer/collections/`, then “Import”;
- a profile: **Profile › Import...** menu, then a folder from `a-importer/profils/`.

After that, do not move the companion folder: the collections point to its media. If you move it, run the script again and import again. Without Python, two other methods are described in the beginner's guide.

## The collections

| File (in `collections/en/`) | Chapter | English name in OBS |
|---|---|---|
| `ch03-premier-enregistrement.json` | 3 | Step by Step — First recording |
| `ch04-projet-02-construire.json` | 4 (Project 2) | Step by Step — Build |
| `ch08-reglages-video.json` | 8 (Project 5) | Step by Step — Video settings |
| `ch09-projet-04-composer.json` | 9 (Project 4) | Step by Step — Compose |
| `ch10-exercice-10-1-realiser.json` | 10 (Exercise 10.1) | Step by Step — Switching |
| `ch11-projet-03-tutoriel.json` | 11 (Project 3) | Step by Step — Tutorial |
| `ch12-projet-08-diffuser.json` | 12 (Project 8) | Step by Step — Broadcast |
| `ch13-projets-06-07-studio.json` | 13 (Projects 6 and 7) | Step by Step — Studio |
| `ch14-projet-09-automatiser.json` | 14 (Project 9) | Step by Step — Automate |
| `ch15-exercice-15-1-a-reparer.json` | 15 (Exercise 15.1) | Step by Step — To repair |
| `ch15-exercice-15-1-corrige.json` | 15 (answer key for Exercise 15.1) | Step by Step — Repaired |
| `ch16-projet-10-emission.json` | 16 (Project 10) | Step by Step — Show |

Each name is unique, in every language. According to the OBS 33.0.3 code, the importer never replaces an existing collection: if the name is already taken, it picks another one for the new collection.

After the import, a few sources need a choice that the file cannot make for you (a window on your screen, the virtual camera): the project sheet says so (`projets/projet-NN.en.md`). The window captures use the “macOS Screen Capture” source: on Windows and Linux it does not exist and stays empty; replace it with your system's window capture.

## The profiles

| Folder (in `profils/en/`) | Systems | Use |
|---|---|---|
| `PAP_Tutoriel_1080p30_x264` | Windows, macOS, Linux | Software demo, slide show (Chapters 3, 8, 11) |
| `PAP_Tutoriel_1080p30_Apple` | macOS | Same use, with the Mac's hardware encoder |
| `PAP_Mouvement_1080p60_x264` | Windows, macOS, Linux | Fast motion, 60 frames per second |
| `PAP_Mouvement_1080p60_Apple` | macOS | Same use, with the Mac's hardware encoder |
| `PAP_Pistes_separees_x264` | Windows, macOS, Linux | Project 5: voice and music on three tracks (Chapter 8) |
| `PAP_Emission_4pistes_x264` | Windows, macOS, Linux | Project 10: recording on four tracks (Chapter 16) |
| `PAP_Emission_4pistes_Apple` | macOS | Same use, with the Mac's hardware encoder |
| `PAP_Direct_local_x264` | Windows, macOS, Linux | Live stream to the local server (Chapters 12 and 16) |
| `PAP_Direct_local_Apple` | macOS | Same use, with the Mac's hardware encoder |

In `profils/en/`, the profile names shown in OBS start with “Step by Step —”, for example “Step by Step — Tutorial 1080p30 (x264)”.

These are **measured starting points**, not universal settings: always check the first file you record. The details of each profile (encoder, bitrate, format, tracks, hardware) are in `documentation/PROFILS.en.md`. No profile contains a recording folder: OBS uses its own (Movies or Videos), unless you run `installer_ressources.py --enregistrements FOLDER`. None contains a real stream key: the “Local live” profiles only target the book's local server, with the dummy key `livre-obs-test`.

## Font for the collections: DejaVu Sans

The texts in the collections (titles, lower thirds, countdown) use the free **DejaVu Sans** font, Book and Bold styles. **Install it before importing a collection.** In our test on macOS, OBS displays nothing at all for a missing font: the titles would stay empty.

- **Where to find it:** in the `polices/` folder of these companion files (`DejaVuSans.ttf` and `DejaVuSans-Bold.ttf`, version 2.34, with their license). It is also published by the DejaVu project: <https://dejavu-fonts.github.io>.
- **macOS:** double-click each `.ttf` file, then click “Install” in Font Book. Restart OBS.
- **Windows**: right-click each `.ttf` file › “Install”. Restart OBS.
- **Linux**: DejaVu Sans ships with most distributions (for example the `fonts-dejavu-core` package on Debian and Ubuntu). Otherwise, copy the files to `~/.local/share/fonts`. Restart OBS.
- **Check:** import the Project 2 collection; the title “Thursday workshop” should appear.

The font is distributed under the Bitstream Vera license, with the Arev additions; the DejaVu project's changes are in the public domain. The book's tests were done with version 2.34; the project's website publishes version 2.37. The files provided in `polices/` are those of version 2.34, unchanged, together with their license notice (`polices/LICENSE-DejaVu.txt`), which must accompany them in every copy.

## The tools, chapter by chapter

Run every command from the root of the companion folder. Replace `YOUR-FILE` with the name of your recording. Each checker script, run with `--langue en`, prints “PASSED” or explains what is missing (“NEEDS REVIEW”); exit code 0 if the check passes, 1 otherwise. `--help` shows how to use each script.

| Chapter | Command |
|---|---|
| 3 | `python3 scripts/verifier_enregistrement.py YOUR-FILE.mov --duree-min 55 --langue en` |
| 3 | `python3 scripts/fenetre_demonstration.py --langue en` (the task list to capture, in a small window; otherwise open `medias/CH03/demonstration.html`) |
| 6, 7 | `python3 scripts/mesurer_niveaux.py YOUR-FILE.mov --crete-max -6 --langue en` (peak, loudness, background noise) |
| 6 | `python3 scripts/mesurer_decalage.py YOUR-FILE.mov --langue en` (clapper: audio − video offset) |
| 8 | `python3 scripts/verifier_enregistrement.py YOUR-FILE.mkv --resolution 1920x1080 --ips 30 --langue en` |
| 8 | `python3 scripts/verifier_pistes.py YOUR-FILE.mkv --langue en` (Project 5: three distinct tracks) |
| 9 | `python3 scripts/comparer_images.py YOUR-IMAGE.png medias/CH09/image-cible-prj04.fr.png --langue en` (Project 4) |
| 10 | `python3 scripts/verifier_sequence.py YOUR-FILE --ordre 1 3 2 5 4 --langue en` (Exercise 10.1) |
| 11 | `python3 scripts/application_demonstration.py --position 960x600+200+150 --langue en` (the calculator to capture) |
| 11 | `python3 scripts/verifier_publication.py YOUR-FILE.mp4 --duree 150 210 --chapitres-min 5 --langue en` (Project 3) |
| 12 | `python3 scripts/horloge.py --langue en` (the clock to capture) |
| 12 | `python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --definition 1920x1080 --ips 30 --debit 3500 4500 --langue en` (Project 8) |
| 15 | `python3 scripts/lire_journal.py --langue en`; `python3 scripts/lire_journal.py FILE.txt --anonymiser copy.txt --langue en` |
| 15 | `python3 scripts/verifier_collection.py COLLECTION.json --langue en` (absolute paths, missing files, devices, unknown types) |
| 16 | `python3 scripts/verifier_emission.py YOUR-SHOW.mov --deroule deroule.json --langue en` (Project 10) |

**The local server (Chapter 12):** see [`serveur/LISEZMOI-SERVEUR.fr.md`](serveur/LISEZMOI-SERVEUR.fr.md) (in French). MediaMTX is not included: you download it from its official page.

**Automating (Chapter 14):** enable the OBS WebSocket server **with authentication**, then, in the `automatisation/en/` folder (English versions of the programs):

```bash
python3 -m venv .venv && source .venv/bin/activate && python -m pip install websockets
read -s OBS_WS_PASSWORD        # paste the password (nothing is displayed), then Return
export OBS_WS_PASSWORD
python ex01_verifier.py
```

The password is not written to any file. By default, the programs connect to `localhost`, port `4455`; the `OBS_WS_HOST` and `OBS_WS_PORT` variables change these values (see `commun.py`). Disable the WebSocket server when you are done. Project 9: complete `prj09_enregistrement.py`, then run `PRJ09_CONDUCTEUR=../conducteur.en.json python -m pytest ../tests -v` (OBS open, server enabled); the tests run the answer key, add `PRJ09_SCRIPT=prj09_enregistrement.py` in front of the command to test your own version. Project 10 (optional): `python prj10_conducteur.py ../conducteur-emission.en.json deroule.json`, with `--diffuser` to stream live to the local server.

## Regenerating the media (optional)

The media are provided. The `scripts/generer_medias_*.py` scripts recreate them; most come out identical to the manifest (SHA-256 checksum). The videos do not always: FFmpeg's animated background (`gradients`) varies from one run to the next. The book's measurements refer to the files provided. These scripts need FFmpeg and the Pillow library. `generer_medias_ch08.py` uses the DejaVu Sans font: set its folder in the `DEJAVU_DIR` variable (by default, the TinyTeX one on macOS).

## Security and privacy

- No script in `scripts/` opens a network port or reads a password. The programs in `automatisation/` connect to the OBS WebSocket server and read its password from the `OBS_WS_PASSWORD` variable, never from a file.
- The OBS WebSocket server listens on all of the computer's network interfaces: keep authentication on, do not open its port to the internet, and disable it when you are done.
- The collections contain no personal paths, and the profiles no real stream key. Never add any to a file you share.
- Before sharing an OBS log, make an anonymized copy (`lire_journal.py --anonymiser`) and read it through.

## Licenses

See [LICENSES.md](LICENSES.md): MIT for the scripts, CC0 1.0 for the original media and the configuration files, CC BY 4.0 for the answer keys and the printable sheets. Full texts in `LICENSES/`.

## Updates and errors

Changes in OBS after version 33.0.3 and corrections to the book are in [`mises-a-jour/`](mises-a-jour/) (`MISES-A-JOUR.en.md`, `ERRATA.en.md`).
