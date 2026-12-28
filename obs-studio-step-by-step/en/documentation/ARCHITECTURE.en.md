# How the companion files are organized

This document explains where each resource is and why. To get started, read `demarrage/GUIDE-DEBUTANT.en.md` instead.

## Principles

1. **One resource, one place.** The media are sorted by chapter in `medias/CHnn/`, only once, even when several projects use them. The collections point to them.
2. **Shared and localized content kept apart.** The media, scripts and settings are shared by the five languages. What you read in OBS (names of scenes, sources and profiles, displayed texts) exists in each language: `collections/<language>/`, `profils/<language>/`. The guides are written in French (suffix `.fr.md`); some of them also exist in English (suffix `.en.md`).
3. **Nothing personal.** No file contains a path specific to one computer, a password or a real stream key. The media paths are resolved on your computer, by `installer_ressources.py` or by OBS itself.
4. **Commands and identifiers are not translated.** File names, script options, setting keys and source type identifiers are the same in every language.

## Folder tree

```text
obs-studio-pas-a-pas-compagnon/
├── README.md, LISEZMOI.md        entry point and instructions (English, with links to the other languages), instructions (French)
├── LICENCES.md, LICENSES.md,     licenses of each folder (French, English)
│   LICENSES/                     and their full texts
├── SHA256SUMS.txt                checksum of every file
├── demarrage/                    beginner's guide
├── collections/<language>/       12 scene collections (fr, en, de, es, nl)
├── profils/<language>/           9 profiles (folders to import as they are)
├── medias/CHnn/                  media by chapter, with their manifest
├── exercices/                    table of exercises: resources, criterion, answer key, validation
├── corriges/CHnn/                answer keys by chapter
├── projets/                      one sheet per project
├── scripts/                      preparation, checker scripts, measurement, demo windows
├── automatisation/               WebSocket: client, examples, Project 9 and its tests, run sheet
├── scripts-obs/                  built-in OBS script (Lua and Python)
├── serveur/                      configuration and instructions for the local server
├── fiches/                       printable sheets and quick reference
├── mises-a-jour/                 changes in OBS after 33.0.3, errata
├── documentation/                this document, compatibility, profiles, media, manifest
└── modeles/, chaines/            sources for regenerating the collections and profiles
```

**The English edition** (`obs-studio-step-by-step-companion-en.zip`) has the same tree, with only the English files: `README.md`, `LICENSES.md`, `collections/en/`, `profils/en/`, the `.en.md` guides and the generated sheets (`projets/projet-NN.en.md`, `exercices/EXERCICES.en.md`, `documentation/PROFILS.en.md`, `documentation/MEDIAS.en.md`). The English versions of the programs are in `automatisation/en/`, `corriges/CH14/en/` and `scripts-obs/en/`. The media come separately, in `obs-studio-pas-a-pas-medias-communs.zip`, shared by every language: unzip it into the companion folder.

## File names

| Resource | Convention | Example |
|---|---|---|
| Collection | `chNN-<project or exercise>-<subject>.json`, sorted by language | `collections/en/ch09-projet-04-composer.json` |
| Collection of a standalone project | same name, language as a suffix | `ch09-projet-04-composer.en.json` |
| Name of the collection in OBS | language prefix, em dash, subject | “Pas à pas — Composer,” “Step by Step — Compose” |
| Profile | `PAP_<use>_<resolution and frame rate>_<encoder>` | `PAP_Tutoriel_1080p30_x264` |
| Name of the profile in OBS | language prefix, use, encoder | “Step by Step — Tutorial 1080p30 (x264)” |
| Media | subject, duration or resolution, language if it contains text | `demo-ch08-1080p60-20s.mp4`, `image-cible-prj04.fr.png` |
| Guide | subject, language | `GUIDE-DEBUTANT.en.md` |

The “Step by Step” prefix (“Pas à pas” in French) makes each name unique in OBS: the book's collections cannot be confused with yours.

## Three ways to import a collection

| Method | Python | What happens | When to use it |
|---|---|---|---|
| A. `installer_ressources.py` | yes | The script replaces the `@@MEDIAS@@` token with the path of the `medias` folder on your computer, in a copy written to `a-importer/` | Complete companion files, several collections |
| B. A project folder | no | The paths start with `./medias/`; the OBS importer resolves them relative to the folder of the imported file | A single project |
| C. Missing files | no | OBS reports the media it cannot find; “Search Directory...” finds them by name | Complete companion files, without Python |

## The complete companion files and the standalone projects

Each `obs-studio-pas-a-pas-projet-NN.zip` archive contains **a copy** of its project's media, tools, answer key and profiles: it works on its own, without the complete companion files. The media are therefore present twice in total (in the complete companion files and in the project archive): this is deliberate, so that readers download only what they need. Within a single archive, no file appears twice, except for exceptions reported by `documentation/MANIFESTE.csv`. In the English edition, the project archives (`obs-studio-step-by-step-project-NN-en.zip`) contain no media: unzip the shared media archive into the project folder.

## Where the files come from

The collections are produced from `modeles/*.modele.json` (structure) and `chaines/*.json` (texts in each language) by `scripts/generer_collections.py`; the profiles, from `modeles/profils.json` by `scripts/generer_profils.py`. The `modeles/catalogue.json` catalog links each collection to its chapter, its project and the settings to make after the import. You do not need these tools to follow the book.
