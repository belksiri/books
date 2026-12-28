# Chapter 13 — Answer keys

Answer keys for Exercises 13.1 and 13.2 and for Projects 6 and 7 (“Virtual camera and presentation studio”). CC BY 4.0 license. Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. No real camera, microphone or video-conferencing application was opened: the virtual camera's “client” was OBS itself.

Differences: mean difference between two images, from 0 (identical) to 255 (black against white), measured on 1280 × 720 renders.

---

## Project 6 — A virtual studio without a physical green screen

**Answer key:** the `collections/en/ch13-projets-06-07-studio.json` collection. It contains “Stage,” “Studio graphics,” the wide, close and slide shots, and “Virtual camera return.” In “Return,” choose the “OBS Virtual Camera” device: it is left empty in the answer key.

**Calculating the close shot.** The presenter takes up the right side of the stage. Keep x from 1030 to 1920 and y from 180 to 680:

- crop: 1030 on the left, 1920 − 1920 = **0** on the right, **180** at the top, 1080 − 680 = **400** at the bottom;
- area kept: 890 × 500; 890 ÷ 500 = 1.78, the 16:9 format: no black bars;
- enlargement: 1920 ÷ 890 = **2.16**, below the 2.5 limit.

**Author's check:** collection reloaded in OBS, in the five languages of the companion files. No missing media. Presenter playing. Difference from the renders in the chapter: 0.6 to 1.2 for the wide shot, 0.3 to 0.9 for the close shot. The texts of the lower third change with the language.

| Finding | Likely cause | Fix |
|---|---|---|
| Presenter in front of the desk | Order of the sources | “Desk” above the presenter in the list |
| Black bars in the close shot | Cropped area outside 16:9 | Recalculate: width ÷ height = 1.78 |
| Green fringe around the presenter | Chroma key too weak | Increase the similarity in small steps (Chapter 9) |
| Presenter missing from a shot that is sent | “Scene” type and video left at its defaults | Uncheck “Restart playback when source becomes active,” restart OBS |

---

## Project 7 — Running a webinar with the virtual camera

**Author's measurements** (step 4, return in OBS):

| Measurement | Value |
|---|---|
| Image received compared with the scene sent | difference 0.32 |
| The same, compared with the mirrored image | difference 72.4: the image received is the right way around |
| Image received compared with black | difference 95.1: the image is not empty |
| Following a change in the scene | 0.1 s |
| “OBS” audio input created in the system | no |
| OBS CPU usage, without virtual camera / with / with a client | 4.39% / 4.18% / 4.11% |

Step 3 (Photo Booth, FaceTime, Camera, Cheese) **was not done**: it would have turned on the Mac's camera. The preview mirroring specific to each application was therefore not observed.

| Finding | Likely cause | Fix |
|---|---|---|
| “OBS Virtual Camera” missing from the application | Extension not allowed (macOS), or application opened before the camera was started | System Settings; restart the application |
| Frozen picture, doubled outlines | “Program” type and return placed in the program | “Scene” type, or return in a projector |
| Text reversed on your side only | The application's preview mirroring | Normal: the other participants read it the right way around |
| No sound for the participants | The virtual camera carries only the picture | Choose the microphone in the application |

---

## Exercise 13.1 — Switching shots during the session

**Settings:** “Program” type; “Virtual camera return” in a projector: right-click the source › “Open Source Projector” › “Windowed”; Fade transition of 300 ms.

| Measurement | Value |
|---|---|
| Projector compared with the program | difference 0.46 |
| Following a change of shot, transition included | 0.42 to 0.53 s (4 changes) |
| Difference after the change | 0.48 to 1.39 |
| Does the presenter move in the return? | yes, the picture changes in under 1 s |

**The trap, verified:** the same return placed **in the program**, with the “Program” type, gives a frozen picture with doubled, colored outlines. The image sent is fed back into itself. The projector avoids the loop, because it is not part of the program.

---

## Exercise 13.2 — A third shot, with no new source

**The calculation.** The slide's frame measures 872 × 490, placed at 134, 164, on a 1920 × 1080 canvas:

- left: **134**;
- right: 1920 − (134 + 872) = **914**;
- top: **164**;
- bottom: 1080 − (164 + 490) = **426**;
- area kept: 872 × 490; 872 ÷ 490 = 1.78, the 16:9 format;
- enlargement: 1920 ÷ 872 = **2.2**.

In “Studio — slide”: the “Stage” scene alone, without “Studio graphics”; transform: “Fit,” 1920 × 1080, then the crop above.

**Author's check:** render compared with the slide alone, difference 0.67; compared with the wide shot, 132.9. The shot shows neither the presenter nor the set.

**Changing slides** (diapo-1 → diapo-2, in “Stage”):

| Shot | Does it change? | Measurement |
|---|---|---|
| Studio — wide shot | yes, in the set's screen | 1.47% of the screen's pixels changed |
| Studio — slide | yes | 1.45% of the pixels changed |
| Studio — close shot | **no** | 0% outside the presenter: the shot starts at x = 1030, the screen ends at x = 1006 |

The two slides have the same background: only the number, the color and the marks change, hence these small percentages.
