# Chapter 6 — Answer keys

Answer keys for Exercises 6.1 and 6.2 (“Audio: sources, levels, monitoring and tracks”). CC BY 4.0 license.

The figures quoted were measured on the author's computer: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Exercise 6.1 — A voice that is too loud

**Expected setting:** fader at around −10 dB. Author's measurement: peak at +1.1 dBFS with the fader at 0 dB; at −8.8 dBFS with the fader at −10 dB.

```bash
python3 mesurer_niveaux.py YOUR-FILE.mov --crete-max -6 --langue en
```

The script prints “PASSED” if the peak stays below −6 dBFS.

**Why the crackle is still audible:** the `voix-trop-forte-30s.wav` file is clipped in its very waveform; the fader lowers the whole sound, distortion included. With a real microphone, lower its gain before OBS.

---

## Exercise 6.2 — Measuring and fixing an offset

**Expected measurement:** audio late by about 200 ms (the `clap-son-200ms.wav` file is offset by 200 ms; OBS adds a variable gap when it starts the two media: the author measured 186 to 265 ms).

**Fix:** the audio is late, so add a “Video Delay (Async)” filter to the clapper video, set to the measured value.

```bash
python3 mesurer_decalage.py BEFORE.mov --langue en
python3 mesurer_decalage.py AFTER.mov --langue en
```

**Author's result, three tests:** after the fix, −2, −14 and −22 ms, below the 33 ms of one frame.

| Finding | Likely cause | Fix |
|---|---|---|
| The measurement does not change after the fix | Sync offset set instead of the filter (audio late) | Late audio is fixed by delaying the picture |
| The offset has changed value | Scene changed or media restarted between the two measurements | Measure again and fix, without changing scenes |
| The script finds no flash | Clapper video hidden or too small | Video visible, and large |
