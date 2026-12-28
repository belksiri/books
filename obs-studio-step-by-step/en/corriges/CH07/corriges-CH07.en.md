# Chapter 7 — Answer keys

Answer key for Exercise 7.1 (“A clear voice: audio filters”). CC BY 4.0 license.

The figures quoted were measured on the author's computer: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, with the companion's noisy voice (a synthetic voice, with no words).

---

## Exercise 7.1 — Clean up a recorded voice

**Expected chain, from top to bottom:**

| Filter | Settings |
|---|---|
| Noise Suppression | RNNoise method |
| Noise Gate | Close Threshold −40 dB; Open Threshold −30 dB; default times |
| 3-Band Equalizer | Low −6 dB |
| Compressor | Ratio 4:1; Threshold −20 dB; Output Gain 4 dB |
| Limiter | Threshold −3 dB |

**Author's measurements** (`mesurer_niveaux.py`):

| File | Background noise | Voice | Difference | Peak |
|---|---|---|---|---|
| No filter | −39.2 dBFS | −9.1 dBFS | 30.1 dB | −0.9 dBFS |
| With the chain | −78.0 dBFS | −14.3 dBFS | 63.7 dB | −5.8 dBFS |

Loudness drops (from −12.6 to −16.4 LUFS): the chain removes the noise and tightens the voice. Raise the compressor's output gain to get the volume back; the limiter protects against peaks.

| Finding | Likely cause | Fix |
|---|---|---|
| Difference barely improved | Order reversed (compressor before suppression) | Arrange them: clean up, shape, protect |
| Beginnings of words cut off | Gate thresholds too high | Lower the Open Threshold |
| Peak above −3 dBFS | Limiter missing or not last | Limiter at the bottom of the list |
