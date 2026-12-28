# Compatibility of the resources

Status as of December 26, 2026. All real-world tests were done on **a single system**: macOS 26 on an Apple silicon Mac (M1 Pro), with OBS Studio 33.0.3 and obs-websocket 5.7.6, from a fresh copy of the companion files (archive unzipped into an empty folder).

Key:

- **Tried**: real test on the system named;
- **Checked**: automatic check of the files, or reading of the OBS 33.0.3 code, without any action in OBS;
- **Per the documentation**: information taken from the official documentation and the OBS source code.

The hands-on checks were carried out on macOS with OBS Studio 33.0.3; the instructions for Windows and Linux are based on the official documentation and the OBS source code. Please report any difference (see `mises-a-jour/`).

## Installation and import

| Resource | macOS | Windows | Linux |
|---|---|---|---|
| Archive and checksums (`shasum -a 256 -c SHA256SUMS.txt`) | Tried: all checksums match | Per the documentation (`certutil -hashfile`) | Per the documentation |
| `scripts/installer_ressources.py`, 5 languages | Tried: 12 collections and 9 profiles prepared per language; without `--enregistrements`, no folder is written | Per the documentation | Per the documentation |
| Method A — collections prepared by the script, then **Scene Collection › Import...** | Tried: all 60 collections (12 × 5 languages) loaded by OBS, all names different, expected scenes, sources, texts and transitions | Per the documentation | Per the documentation |
| Method B — a project folder, without Python | Checked: the OBS 33.0.3 importer rule applied to the 10 project archives, all `./medias/…` paths resolved | Per the documentation | Per the documentation |
| Method C — **Check for Missing Files** › **Search Directory...** | Checked (OBS 33.0.3 code: search by file name) | Per the documentation | Per the documentation |

## Profiles

| Profile | macOS | Windows | Linux |
|---|---|---|---|
| Tutorial 1080p30, Motion 1080p60, Separate tracks, Show 4 tracks, Local live — **x264** | Tried: successful recording (or local live stream) for each one, no frames lost | Per the documentation: x264 exists on all three systems | Per the documentation |
| Tutorial 1080p30, Motion 1080p60, Show 4 tracks, Local live — **Apple** | Tried, same result | Not applicable (macOS only) | Not applicable |

Measurements made on a single Mac: these are starting points. On another computer, start with a 30 s test (Chapter 8).

## Tools

| Resource | macOS | Windows | Linux |
|---|---|---|---|
| `verifier_enregistrement.py`, `verifier_pistes.py` | Tried (passing cases and rejected cases) | Per the documentation | Per the documentation |
| `comparer_images.py` (Project 4) | Tried | Per the documentation | Per the documentation |
| `serveur/mediamtx-livre.yml` (MediaMTX 1.23.0, not included) | Tried: listens on the machine only (127.0.0.1:1935), dummy key accepted, other key rejected | Per the documentation | Per the documentation |
| `verifier_direct.py`, `horloge.py` | Tried (live streams of 15 to 280 s; rejected case: no live stream) | Per the documentation | Per the documentation |
| Virtual camera (Project 6) | Tried, with OBS itself as the client; no video-conferencing application opened | Per the documentation | Per the documentation (v4l2loopback) |
| `automatisation/` (examples, `commun.py`, `obsclient.py`) | Tried with Python 3.12 and `websockets`; error cases tried (password missing or wrong, OBS closed, server disabled, unknown scene) | Per the documentation (`.venv\Scripts\activate`, `$env:` in PowerShell) | Per the documentation |
| Project 9 (`prj09_enregistrement.py` and its tests) | Tried in all 5 languages | Per the documentation | Per the documentation |
| Project 10 (`prj10_conducteur.py`, `verifier_emission.py`) | Tried; the 12 listening and viewing points of the checklist remain to be judged by a person | Per the documentation | Per the documentation |
| Built-in scripts `journal_scenes.lua` and `.py` | Tried (Lua; Python 3.11 in “framework” format) | Per the documentation (64-bit Python required) | Per the documentation |
| `lire_journal.py`, `verifier_collection.py` | Tried | Per the documentation (Windows locations provided for in the code) | Per the documentation |
| `generer_medias_*.py` (optional, Pillow) | Tried; the Chapter 8 video is not reproduced byte for byte (random background), which is why it is supplied | Per the documentation | Per the documentation |

## System-specific sources

The collections contain sources specific to macOS: **macOS Screen Capture** and the video device source. On Windows or Linux, OBS reports them as unavailable; replace them with your system's display or window capture and camera source (Chapters 3 and 13).

## Font

The texts in the collections use **DejaVu Sans** (Book and Bold). It is supplied in `polices/` (version 2.34): install it before importing a collection (see `README.md`). Tried on macOS: font recognized by OBS, no text outside the picture. On Linux, it is often already installed.
