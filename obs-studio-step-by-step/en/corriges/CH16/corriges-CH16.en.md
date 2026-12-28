# Chapter 16 — Answer key for Project 10

Answer key for Project 10 (“Final project: producing a complete show”). CC BY 4.0 license. Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3; local MediaMTX 1.23.0 server on 127.0.0.1, never exposed to the internet.

---

## Project 10 — Producing a complete show

**Answer key:** the `collections/en/ch16-projet-10-emission.json` collection (“Step by Step — Show”). It contains six show scenes, which reuse the studio scenes from Project 6 by reference, as well as the Fade and Stinger transitions. The run sheet is `automatisation/conducteur-emission.<language>.json` (`conducteur-emission.en.json` in English).

**Tracks:**

| Source | Tracks | Muted |
|---|---|---|
| Presenter (green screen) | 1 and 2 | no |
| Guest (video) | 1 and 3 | no |
| Music | 1 and 4 | no |

In our first test, the tracks set over WebSocket had not been kept in the collection file, which OBS had not saved again: that is why it failed (see below). Before running the show, check the tracks again in the advanced audio properties.

**Author's test (T-PRJ10, second run, passed):** run by `prj10_conducteur.py --diffuser`; Apple H.264 hardware recording at 8,000 kb/s, live stream to the local server at 4,000 kb/s.

```
OK   A1 vidéo lisible              h264 1920x1080  (+1 pt)
OK   A2 définition 1920x1080       1920x1080  (+1 pt)
OK   A3 images par seconde ≈ 30    30.00
OK   A4 durée de 8 à 10 min        8.33 min  (+1 pt)
OK   B1 quatre pistes audio        4 piste(s)  (+1 pt)
OK   B2 chaque piste audible       1: -15 dB ; 2: -17 dB ; 3: -16 dB ; 4: -31 dB  (+1 pt)
OK   B3 pistes 2, 3, 4 distinctes  2-3: 0.11 ; 2-4: -0.98 ; 3-4: -0.12  (+1 pt)
OK   C1 déroulé dans l'ordre       Générique → Présentation → Démonstration → Invité → Conclusion → Fin de l'émission  (+1 pt)
OK   C2 images perdues < 0,5 %     0.00 %  (+1 pt)
Points automatiques : 8 sur 8
RÉUSSI
```

(Output of the author's test, with the script's French messages and the French collection: in English, the scenes in C1 are Opening → Presentation → Demonstration → Guest → Conclusion → End of show. “NON” = no, “RÉUSSI” = passed; with `--langue en`, the script prints “NO” and “PASSED.”)

The run sheet kept to the planned times within 0.1 s: last scene at 480.1 s instead of 480 s, end at 500.1 s. None of the 15,008 frames was lost. The live stream, monitored for 420 s by `verifier_direct.py`, gave 29.99 frames per second, 4,000 kb/s and a keyframe every 2 s at most, with AAC audio at −20.1 dB: RÉUSSI (passed).

**First test, FAILED (author's test log, not supplied):** B3 “NON” (no). Tracks 2, 3 and 4 were identical (correlations of 1.00) and the presenter was muted. The tracks had been set over WebSocket, but the collection had not been saved. The chapter cites this test in the “What you should see” box in section 16.5.

**The 12 manual points** are scored by listening and watching, with the chapter's checklist in hand (readable titles, keying without a fringe, guest's lower third not covering the face, intelligible voices, music under the voices, ending without a cut…). They were not scored for this answer key: no listening on headphones was done for the book, and these points depend on the judgment of the person listening.

Target total before going to a public live stream: at least 16 out of 20, including the 8 automatic points.

| Finding | Likely cause | Fix |
|---|---|---|
| B3 “NO” (French output: “NON”), correlations 1.00 | Sources left on all tracks | Track table, then save the collection |
| Track 2 silent | Presenter muted | Unmute in the mixer |
| C1: a scene is missing | Scene renamed after the run sheet was written | Fix the run sheet or the collection |
| A4: 7 min 59 s | Recording started after the opening | Start the recording before the first scene |
