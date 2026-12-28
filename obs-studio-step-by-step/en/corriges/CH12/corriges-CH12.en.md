# Chapter 12 — Answer keys

Answer keys for Exercise 12.1 and Project 8 (“Streaming live without risk”). CC BY 4.0 license. Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, MediaMTX 1.23.0 server on `127.0.0.1` (loopback, no outside network). No public live stream was made; the key used, `livre-obs-test`, is a dummy key.

---

## Exercise 12.1 — Three bitrates, one verdict

**Settings:** Simple output, hardware encoder (Apple VT H264), audio 160 kb/s, 1920 × 1080 at 30 fps; server `rtmp://127.0.0.1:1935/livre`. For each bitrate, one minute of live streaming, then:

```
python3 verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --debit MIN MAX --langue en
```

with MIN and MAX at ± 15% of the requested bitrate.

| Requested bitrate | Bounds (± 15%) | Received bitrate | Keyframes | Dropped frames | Verdict |
|---|---|---|---|---|---|
| 2,500 kb/s | 2,125 – 2,875 | 2,503 kb/s | 1.97 s at most | 0 / 1,876 | RÉUSSI (passed) |
| 4,000 kb/s | 3,400 – 4,600 | 3,982 kb/s | 1.97 s at most | 0 / 1,874 | RÉUSSI (passed) |
| 6,000 kb/s | 5,100 – 6,900 | 6,000 kb/s | 1.96 s at most | 0 / 1,876 | RÉUSSI (passed) |

On the loopback, the “network” limits nothing: all three bitrates get through. On a real connection, the upload speed is what decides.

**The calculation for an upload speed of 5,000 kb/s:**

- 75% of 5,000 = **3,750 kb/s** in total, audio included;
- audio: 160 kb/s → video: 3,750 − 160 = 3,590 kb/s;
- rounded choice: **3,500 kb/s of video** + 160 of audio = 3,660 kb/s. That is below the limit.

With 3,500 kb/s, set the output to **720p at 30 fps**: that is above YouTube's minimum for this resolution (3,000) and the bitrate recommended by Twitch (3,000). 1080p needs at least 4,500 to 5,000 kb/s (bitrate table in the chapter, ⚑ to be checked again on the platform).

| Finding | Likely cause | Fix |
|---|---|---|
| “actual video bitrate” NO (French output: “débit vidéo réel” NON), very low | Almost static scene: the encoder saves bits | Normal for a static screen; measure on an animated scene |
| “keyframe interval” NO (French output: “intervalle images clés” NON) (8 s) | Custom server + x264 in Simple output | Hardware encoder, or Advanced mode with a 2 s interval |
| “connection” NO (French output: “connexion” NON) | MediaMTX not started, or a different key | Start the server; same key in OBS and in the address |

---

## Project 8 — A full local dress rehearsal of a live stream

**Answer key:** the `collections/en/ch12-projet-08-diffuser.json` collection (“Waiting screen,” “Live — rehearsal,” “End of stream”). In “Clock,” choose the `horloge.py` window.

**Rehearsal sheet completed by the author** (third run):

| Measurement | Value |
|---|---|
| Stream duration | 300.8 s |
| Frames sent, dropped | 9,024, **0** |
| Frames missed (rendering), skipped (encoding) | 1, 0 |
| Average bitrate (OBS statistics) | 4,173 kb/s |
| Checker script, 280 s | RÉUSSI (passed): h264 1920 × 1080, 29.99 fps, 4,001 kb/s, keyframes 1.97 s at most, no gaps, AAC audio 160 kb/s |
| Latency (median of 7 readings) | 1.61 s (from 1.58 to 1.64 s) |
| Outage: server restarted after | 10.1 s |
| Stream resumed | 0.3 s after the restart; checker script RÉUSSI (passed) over 15 s |
| Recorded file | 335 s, picture and sound |

**Excerpt from the OBS log during the outage** (abridged):

```
Disconnected from rtmp://…/livre
Output 'simple_stream': Reconnecting in 2.00 seconds..
Connection to rtmp://…/livre failed: -2
Output 'simple_stream': Reconnecting in 3.01 seconds..
Output 'simple_stream': Reconnecting in 4.54 seconds..
Connection to rtmp://…/livre failed: -2
Connection to rtmp://…/livre (127.0.0.1) successful
```

Code −2 means “could not connect”: the server was stopped. That is expected during the outage.

| Finding | Likely cause | Fix |
|---|---|---|
| The checker script rejects the end | Outage during the end scene, with no audio | Cut during “Live — rehearsal” |
| Endless “Reconnecting” | Server not restarted, or address changed | Restart MediaMTX with the same settings file |
| Latency unreadable | Clock hidden or too small in the player | Enlarge the player window; clock shown large |
| Black clock in OBS | Window not chosen, or screen locked | Properties of “Clock”; do not lock the screen |
