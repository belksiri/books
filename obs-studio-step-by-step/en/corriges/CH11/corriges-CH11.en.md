# Chapter 11 — Answer keys

Answer keys for Exercise 11.1 and Project 3 (“Tutorials and software demos”). CC BY 4.0 license. Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Nothing was uploaded.

---

## Project 3 — A three-minute narrated demo

**Answer key:** the `collections/en/ch11-projet-03-tutoriel.json` collection (six scenes), with your window chosen in “Application capture.”

**Author's measurement** (`verifier_publication.py FILE --duree 150 210 --chapitres-min 5`):

```
OK   Conteneur                    .mp4
OK   Vidéo                        h264 1920×1080
OK   Images par seconde           30.00
OK   Audio                        aac 2 can.
OK   Durée                        189.7 s
OK   Images noires > 0.5 s        0
OK   Silences > 5.0 s             0
OK   Marqueurs posés              5
       16.1 s  Sans nom 1
       51.1 s  Sans nom 2
       91.1 s  Sans nom 3
      131.1 s  Sans nom 4
      176.1 s  Sans nom 5
RÉUSSI
```

(Output of the author's test, with the script's French messages and OBS in French: “Sans nom” is the name OBS gives to unnamed chapters, “Unnamed” in an English interface. “RÉUSSI” = passed; with `--langue en`, the script prints “PASSED.”)

| Finding | Likely cause | Fix |
|---|---|---|
| “Silences > 5.0 s” at the end | Stopped after the end of the commentary | Stop during the last sentence |
| “Duration” NO (French output: “Durée” NON) | Segments too long or too short | Follow the rundown; rehearse once |
| Fewer than 5 markers | ⌥M pressed with the calculator in front, or MKV format | Click in OBS before ⌥M; hybrid MP4 |
| Black capture | Window not chosen | Properties of “Application capture” |

---

## Exercise 11.1 — The pre-publication check

**The author's faulty file** (MKV, 5 s of black, commentary cut off, 30 s):

```
NON  Conteneur                    .mkv
OK   Vidéo                        h264 1920×1080
OK   Images par seconde           30.00
OK   Audio                        aac 2 can.
NON  Durée                        30.6 s
NON  Images noires > 0.5 s        1 : 0.0–5.3 s
NON  Silences > 5.0 s             1 : 0.0 s
NON  Marqueurs posés              0
À REVOIR
```

**Checklist completed for the author's project:** personal data: none (window only, fictitious data); audio: commentary present from start to finish, −17 LUFS; legibility: text of 16 pt and larger readable at 480p (measurement from the chapter); start and end: 16 s welcome, 14 s ending, no black; chapters: five, one per segment, to be renamed on the platform; file: RÉUSSI.
