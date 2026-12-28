# Beginner's Guide: installing and using the companion files

This guide only assumes that you know how to open a folder and launch a program. It has ten steps; each one ends with **Check**, which tells you what you should see before moving on.

> **Systems.** The hands-on checks were carried out on **macOS** (Apple silicon) with **OBS Studio 33.0.3**; the instructions for Windows and Linux are based on the official documentation and the OBS source code.

## Step 1 — Get the resources

The English companion files come in three archives:

- **the complete companion files** (`obs-studio-step-by-step-companion-en.zip`): all chapters, with the English guides, collections and profiles, but without the media;
- **the shared media** (`obs-studio-pas-a-pas-medias-communs.zip`): the demo media, the same for every language of the book;
- **one folder per project** (`obs-studio-step-by-step-project-01-en.zip` to `obs-studio-step-by-step-project-10-en.zip`): a single project, which can be imported into OBS without Python once the shared media are unzipped into it.

The download address is given at the beginning of the book. The `SHA256SUMS.txt` file, published next to the archives, lets you check that an archive is intact:

```bash
shasum -a 256 -c SHA256SUMS.txt                 # macOS, Linux
certutil -hashfile obs-studio-step-by-step-companion-en.zip SHA256    # Windows: compare with the file
```

**Check:** the command prints `OK` for the archive you downloaded.

## Step 2 — Unzip

Double-click the archive (macOS, Windows) or run `unzip obs-studio-step-by-step-companion-en.zip` (Linux). Put the resulting folder **in its permanent location**, for example in your Documents folder: the collections remember where the media are.

Then put `obs-studio-pas-a-pas-medias-communs.zip` **inside** that folder and unzip it there (double-click, or `unzip obs-studio-pas-a-pas-medias-communs.zip`): it creates the `medias` folder. On Windows, “Extract All” proposes a new folder named after the archive: choose the companion folder itself instead.

Avoid a synced folder whose files are not always present on the disk (“on-demand” storage): OBS would not be able to read the media.

**Check:** the folder contains `README.md`, `collections`, `medias`, `profils` and `scripts`.

## Step 3 — Install OBS Studio

Install OBS Studio from its official website, <https://obsproject.com>. The book describes version **33.0.3**. Chapter 2 explains the installation, the first launch and the macOS permissions in detail.

**Check:** the title bar of the OBS window starts with “OBS 33.0.3.”

## Step 4 — Install the DejaVu Sans font

The texts in the collections use the free **DejaVu Sans** font. Without it, in our test on macOS, OBS displays **nothing**: the titles stay empty.

1. Download the font from the DejaVu project's website, <https://dejavu-fonts.github.io>. You only need the `DejaVuSans.ttf` and `DejaVuSans-Bold.ttf` files.
2. Install them:
   - **macOS**: double-click each file, then click “Install” in Font Book;
   - **Windows**: right-click each file › “Install”;
   - **Linux**: it is often already present (the `fonts-dejavu-core` package on Debian and Ubuntu); otherwise, copy the files to `~/.local/share/fonts`.
3. Quit OBS if it is open, then launch it again.

**Check:** in Step 6, the Project 2 title “Thursday workshop” appears.

## Step 5 — Import a profile

A **profile** holds the output settings: resolution, frames per second, encoder, format, tracks. The `profils/en/` folder offers nine of them (the other languages are in the other editions of the companion files).

1. Choose the profile: the **x264** variant works on every system; the **Apple** variant uses the Mac's hardware encoder and only works on macOS. The table in `documentation/PROFILS.en.md` gives the use of each one.
2. In OBS: **Profile › Import...** menu, then choose the profile's **folder** (for example `PAP_Tutoriel_1080p30_x264`), not a file inside it.
3. Open it: **Profile** menu, then its name (“Step by Step — Tutorial 1080p30 (x264)”).

The profile does not contain a recording folder: OBS saves the videos in its usual folder (Movies or Videos). To choose another one: “Settings” button, “Output” tab.

**Check:** the “Video” tab of the settings shows 1920x1080 and the profile's frames-per-second value.

## Step 6 — Import a scene collection

A **collection** holds the scenes, sources, filters and transitions of an exercise or a project. There are three methods to choose from; all of them give the same result.

### Method A — with Python (recommended for the complete companion files)

```bash
cd obs-studio-step-by-step-companion-en
python3 scripts/installer_ressources.py --langue en
```

The script writes a copy of each collection to `a-importer/collections/`, pointing to the media in **your** folder. It does not modify OBS. Then, in OBS: **Scene Collection › Import...** menu, “Browse...” button, choose a file from `a-importer/collections/`, then “Import.”

Python 3 comes preinstalled on most Linux systems; on macOS, the first `python3` command offers to install Apple's developer tools; on Windows, install it from <https://www.python.org>. `python3 scripts/installer_ressources.py --liste` lists the available collections.

### Method B — without Python: a project folder

Unzip the project's archive, for example `obs-studio-step-by-step-project-02-en.zip`, then unzip the shared media archive (`obs-studio-pas-a-pas-medias-communs.zip`) into the project folder. In OBS: **Scene Collection › Import...**, “Browse...” button, choose the `.json` file for your language **at the root of that folder** (for example `ch04-projet-02-construire.en.json`), then “Import.”

The media are referenced by paths that start with `./medias/`. According to the importer code in OBS 33.0.3, these paths are resolved relative to the folder of the imported file: OBS finds the media without any further setting. If you move the folder later, import again.

### Method C — without Python: the complete companion files

1. In OBS: **Scene Collection › Import...**, “Browse...”, a file from `collections/en/`, then “Import.”
2. Open the collection from the **Scene Collection** menu. OBS shows the “Missing Files” window: the media are marked “Missing,” because the file does not yet know where your folder is.
3. Click “Search Directory...”, then choose the companion's `medias` folder. OBS looks for each file by name, in the folder and its subfolders.
4. Check that every line has changed to “Found,” then click “Apply.”

One precaution: the `voix-demo-30s.wav` file exists in both `medias/CH06/` and `medias/CH08/`, with two different contents. For the Chapter 8 collection, choose the `medias/CH08` folder directly in step 3. If the window does not open by itself, the **Scene Collection › Check for Missing Files** menu displays it.

**Check (all methods):** the collection appears in the **Scene Collection** menu under its name (“Step by Step — Build” for Project 2); its scenes are displayed; no source is crossed out or empty, apart from those in Step 7.

## Step 7 — Finish the settings that depend on your computer

A collection cannot choose a window on your screen or a device for you. Each project's sheet (`projets/projet-NN.en.md`) says what to do; in short:

- **a window capture** (“Demo capture,” “Application capture,” “Clock”): first open the window to capture (demo page, calculator, clock), then choose it in the source's properties;
- **the virtual camera** (“Return,” Project 6): start the virtual camera, then choose the “OBS Virtual Camera” device in the source's properties.

On Windows and Linux, the collection's window captures use the macOS source, which does not exist on those systems: they stay empty. Add your system's window capture instead (Chapter 3).

**Check:** the OBS preview shows the expected picture (compare it with the figure in the book).

## Step 8 — Find the media

The media are in `medias/` (from the shared media archive), one folder per chapter (`medias/CH05/`…). The `documentation/MEDIAS.en.md` file gives, for each one: description, duration, resolution, size, checksum and the projects that use it. All of them are original works, free to use (CC0 1.0): you can show them in your own videos.

**Check:** `medias/CH08/demo-ch08-1080p60-20s.mp4` plays in a video player.

## Step 9 — Do an exercise and check the result

1. Read the exercise in the book, then its row in `exercices/EXERCICES.en.md`: resources, success criterion, answer key.
2. Do the exercise, then run the checker script it names, from the root of the companion folder. For example, in Chapter 3:

   ```bash
   python3 scripts/verifier_enregistrement.py ~/Movies/YOUR-FILE.mov --duree-min 55 --langue en
   ```

   It prints “PASSED” or explains what is missing (“NEEDS REVIEW”). You need **FFmpeg** (`ffprobe`): <https://ffmpeg.org>; on macOS, `brew install ffmpeg` if you use Homebrew.
3. Without Python, check the book's success criterion by hand: most of them can be checked by eye or in **Settings**.

**Check:** the result meets the exercise's success criterion.

## Step 10 — Read the answer key

The answer keys are in `corriges/CHnn/corriges-CHnn.en.md`, one file per chapter. Each one gives the method, the expected result and the common mistakes. Read it **after** you have tried: you learn more from a mistake you find yourself. The collection supplied with a project is also an answer key: open it next to yours to compare.

## Differences between systems

| Item | macOS (tried) | Windows (per the documentation) | Linux (per the documentation) |
|---|---|---|---|
| Profiles | x264 and Apple | x264; NVENC, AMF or QuickSync hardware encoders, depending on the graphics card | x264; hardware encoders depending on the graphics card and drivers |
| Window capture | “macOS Screen Capture,” “Screen & System Audio Recording” permission | Windows window capture | PipeWire screen capture (Wayland) or Xcomposite window capture (X11) |
| Virtual camera | system extension, to be allowed | built in | `v4l2loopback` module |
| Python command | `python3` | `py` or `python` | `python3` |
| Activating the virtual environment (Chapter 14) | `source .venv/bin/activate` | `.venv\Scripts\activate` | `source .venv/bin/activate` |

The Windows and Linux sources are described from the OBS 33.0.3 source code; their exact name in your interface may differ.

## Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| The titles stay empty | DejaVu Sans missing | Step 4, then restart OBS |
| “Missing Files” window | Collection imported without Python (Method C) or folder moved | “Search Directory...” › `medias`; or run `installer_ressources.py` again and import again |
| A window capture is black | Window not chosen yet, or capture permission denied | Step 7; Chapter 2 for the macOS permissions |
| `python3: command not found` | Python not installed | Step 6, Method A; or Methods B and C, without Python |
| `ffprobe` not found | FFmpeg not installed | Step 9 |
| The profile does not appear | A file was chosen instead of the folder | Step 5: choose the profile's folder |

Chapter 15 of the book is devoted to troubleshooting; `python3 scripts/verifier_collection.py COLLECTION.json --langue en` reports a collection's absolute paths, missing files and unknown source types.
