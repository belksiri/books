# Chapter 15 — Answer keys

Answer keys for Exercises 15.1 and 15.2 (“Performance, troubleshooting and backup”). CC BY 4.0 license. Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Audio levels read through obs-websocket (`InputVolumeMeters`), not on headphones.

---

## Exercise 15.1 — Repair a broken collection

**Answer key:** the `collections/en/ch15-exercice-15-1-corrige.json` collection. The collection to repair, `collections/en/ch15-exercice-15-1-a-reparer.json`, is derived from it with five deliberate faults, one per symptom in the chapter.

| # | Symptom | Cause | Diagnosis | Repair | Check |
|---|---|---|---|---|---|
| 1 | “Missing Files” window; black background in “Lesson” | Wrong file name: `fond_cours.png` instead of `fond-cours.png` | `verifier_collection.py`: “fichier introuvable sur ce poste” (file not found on this computer) | Point to `fond-cours.png` (`medias/CH09` folder) | The collection reopens without the window; the background is visible |
| 2 | Empty capture area | “Demo capture”: no window chosen (`window = 0`): a window capture always has to be chosen again on another computer | Properties of the capture; `verifier_collection.py` reports the window ID | Choose the window you want | The window appears and follows its changes |
| 3 | No voice | “Lesson voice” source muted | The audio meter does not move; the mute icon is on | Unmute it | The audio meter moves |
| 4 | Clipped voice, once unmuted | “Gain” filter at +24 dB on the voice | The peak reaches the top of the audio meter | Remove the filter, or set it back to 0 dB | Peaks below −3 dB |
| 5 | Voice late compared with the picture | 400 ms sync offset on the voice | Advanced Audio Properties: “Sync Offset” column | Set it back to 0 ms | Picture and sound match (method from Chapter 6) |

**Author's test (passed, collection in French)**

| Measurement | Before repair | After repair |
|---|---|---|
| “Missing Files” window on opening | yes | — |
| `verifier_collection.py` | code 1: “Fond du cours” not found; “Capture de la démonstration” with `window = 0` | — |
| Mean luminance of the “Lesson” render (0 to 255) | 2.3 | 238.8 |
| Voice muted | yes | no |
| Voice peak | +18 dBFS (unmuted, gain present) | −6 dBFS |
| Voice sync offset | 400 ms | 0 ms |
| Mean difference from the answer key's render (0 = identical) | — | 3.79 |

(The test used the French collection: “Fond du cours” and “Capture de la démonstration” are the French names of “Lesson background” and “Demo capture.”)

The remaining difference comes from the captured window, which is not the same as in the answer key.

A first run of the test, with only the first four faults, gave similar values: luminance 2.3 then 238.9; peak −6 dBFS after repair; difference 3.96. The fifth fault was added afterward so that the exercise also assesses synchronization.

---

## Exercise 15.2 — Back up and restore

**Author's test (passed):** the files of the “Pas à pas — Émission” collection (“Step by Step — Show” in English) and of the book's profile were copied to a test folder, which amounts to exporting them. The copy of the collection was then reloaded under another name. The “Export” and “Import” menus were not driven by script: their dialog boxes are the system's.

| Check | Result |
|---|---|
| Scenes | the same 10 scenes, in the same order |
| Sources | the same 17 sources |
| Files of the exported profile | `basic.ini`, `recordEncoder.json` |
| Sensitive fields in the exported profile | 0 (no streaming service configured in this profile) |
| `verifier_collection.py` | code 0; absolute paths reported, under `/Users/Shared`, all present |

**What the export does not contain:** the media themselves (only their paths), the plugins, the built-in scripts and the WebSocket server password. A profile that contains a stream key (`service.json`) is never shared.

| Finding | Likely cause | Fix |
|---|---|---|
| “Missing Files” window after import on another computer | Media in another location | “Search Directory...”, or `verifier_collection.py --corriger` |
| Output settings lost | Profile not exported | Export the profile too |
| Sources laid out differently | Collection created for another resolution | Scene Collection › Set Base Resolution (section 15.7) |
