# Chapter 10 — Answer keys

Answer keys for Exercises 10.1 and 10.2 (“Transitions, Studio Mode, and live switching”). CC BY 4.0 license. Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Exercise 10.1 — Switch a sequence from the keyboard

**Expected hotkeys:** in Settings › Hotkeys, filter “Switch to scene”: Shot 1 = ⌥1, Shot 2 = ⌥2, … Shot 5 = ⌥5. On a French AZERTY keyboard, OBS shows ⌥&, ⌥É, ⌥", ⌥', ⌥(: that is normal.

**Author's measurement** (`verifier_sequence.py FILE --ordre 1 3 2 5 4`):

```
plan 1      0.0 s →    4.1 s   (4.2 s)
plan 3      4.5 s →    8.2 s   (3.8 s)
plan 2      8.6 s →   12.4 s   (3.9 s)
plan 5     12.7 s →   16.5 s   (3.9 s)
plan 4     16.8 s →   20.8 s   (4.1 s)
Ordre vu      : 1 3 2 5 4
Ordre imposé  : 1 3 2 5 4
RÉUSSI
```

(Output of the author's test, with the script's French messages: “plan” = shot, “Ordre vu” = order seen, “Ordre imposé” = required order, “RÉUSSI” = passed. With `--langue en`, the script prints “Order seen,” “Required order” and “PASSED.”)

The 0.3 to 0.4 s between two shots are the 300 ms fade.

| Finding | Likely cause | Fix |
|---|---|---|
| A key does nothing (Mac) | OBS was not the active application | Click in OBS before you start; or grant input monitoring |
| “Plans trop courts” (shots too short) | Two key presses too close together | Count to four between two key presses |
| Different order seen | Wrong key, or hotkey assigned to the wrong scene | Read the Hotkeys page again |
| The first shot seen is not 1 | Recording started on another scene | Click “Shot 1” before you start |

---

## Exercise 10.2 — Prepare in Multiview

Before you click “Transition”: preview (top left) = Shot 4; program (top right) = the previous scene, whose thumbnail has a red border. Afterward: program = Shot 4, with Shot 4's thumbnail outlined in red; the preview takes the previous scene (swap). If clicking the thumbnail changes the program directly, Studio Mode was not turned on.
