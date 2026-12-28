# Chapter 9 — Answer keys

Answer keys for Exercise 9.1 and Project 4 (“Compositing: video filters, masks, and keying”). CC BY 4.0 license.

The figures quoted were measured on the author's computer: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, with the companion's media (synthetic drawings, no real camera).

---

## Exercise 9.1 — Bring back the colors

**Expected settings** (“Color Correction” filter on the dull video):

| Setting | Value | Why |
|---|---|---|
| Contrast | 0.60 | The dull video has its contrast reduced to 80% |
| Saturation | 0.50 | Its saturation is reduced to 55% |
| Brightness | 0.02 | It was darkened by 0.05; the contrast makes up the rest |
| Color Multiply | `#fff4ff` | Lowers the green slightly to offset the blue-green cast |
| Gamma, hue, opacity | default | — |

**Author's measurements** (`comparer_images.py`, tolerance 6% per quarter of the image):

| Image | Most different quarter | Verdict |
|---|---|---|
| Dull video, no filter | 94.9% | À REVOIR (needs review) |
| With the settings above | 5.8% | CONFORME (passed) |

The result is just below the tolerance: small setting differences are enough to go over it. Adjust in small steps (0.05) while watching the cheek and the shirt. These settings are the best of 81 combinations tried (mean RGB difference 53 → 13.8 over three areas).

| Finding | Likely cause | Fix |
|---|---|---|
| Greenish picture | Multiply too strong | Go back to `#ffffff`, then lower a single channel |
| Still dull | Saturation or contrast at 0 | Raise them |
| “NEEDS REVIEW” in a single quarter | One area poorly corrected (background or shirt) | Compare the difference image (`--ecarts ecarts.png`) |

---

## Project 4 — Dress up an educational video

**Answer key:** the `collections/en/ch09-projet-04-composer.json` collection, to be prepared with `installer_ressources.py --langue en` (see `README.md`). It contains:

| Scene | Items, from bottom to top | Filters |
|---|---|---|
| Name lower third | Lower third background, Name (“Léa”), Role (“Trainer”) | — |
| Lesson graphics | Lesson title, Name lower third (scene, show transition: Fade 300 ms) | — |
| Lesson — round webcam | Lesson background, Webcam (cropped 280 px on the left and right, × 0.667), Round frame, Lesson graphics | Webcam: Color Correction; Apply LUT (lut-chaude.cube, 0.5); Image Mask/Blend (masque-rond.png, alpha channel) |
| Lesson — green screen | Lesson background (reference), Presenter (green screen) cropped 300 px on each side, Lesson graphics | Presenter: Chroma Key (green, default settings); Apply LUT (0.5) |

**Author's measurements:** capture of the output compared with `image-cible-prj04.fr.png`: 0% in each quarter, CONFORME (passed). Control without color correction: 20.1% in one quarter, À REVOIR (needs review); French messages of the script at the time of the test. Collection reloaded in OBS: rendering 0.6%, CONFORME.

**Limitation:** without the mask, the checker script still answers “PASSED,” because the corners of the video are light gray on a light gray background. Check the round shape by eye.
