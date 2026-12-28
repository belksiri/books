# Chapter 8 — Answer keys

Answer keys for Exercises 8.1 to 8.3 and for the project in Chapter 8 (“Video settings and high-quality recording”).

The figures quoted were measured on the author's computer: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, with the companion's demo scene. **Your figures will be different**: that is normal. What matters is the reasoning and the checks.

---

## Exercise 8.1 — Three videos, three setups

No answer is the only right one. Here is a reasonable solution and what justifies it.

| | (a) Spreadsheet tutorial, 20 min | (b) Fast-paced video game | (c) Interview that cannot be redone |
|---|---|---|---|
| Resolution | Base = output = resolution of the useful screen area (often 1920 × 1080) | 1920 × 1080; 1280 × 720 if the computer struggles | 1920 × 1080 |
| Frames per second | 30 | 60 | 30 |
| Encoder | Hardware if available, otherwise x264 | Hardware: the processor is already busy with the game | Hardware, to keep some headroom |
| Rate control | Constant quality (x264 CRF 20, Apple Quality 65) | Constant quality, or a high bitrate if space is limited | Constant quality |
| Format | MKV or hybrid format | MKV or hybrid format | MKV or hybrid format; voices on separate tracks |

**Expected justifications, one sentence per choice:**

- **(a)** The text of a spreadsheet must stay sharp: you do not reduce the output resolution. 30 frames per second are enough for mouse movements. Constant quality saves space when the picture changes little: on our scene, x264 CRF 20 gives 42 MB per minute, against 61 in CBR at 8 Mb/s.
- **(b)** Fast motion needs 60 frames per second. A hardware encoder leaves the processor to the game: on our Mac, the Apple hardware encoder at 60 fps uses about 0.6 core, against 1.2 for x264.
- **(c)** A lost file cannot be recovered. So you choose MKV, the format that best survived our abrupt stops (38 s recovered out of 40, even when the writing program stops too), you check the disk space before starting (Chapter 8, “Planning disk space”) and you make a 20-second test. With separate tracks, each voice can be fixed in editing.

**Checking the success criterion (setup a):**

```bash
python3 verifier_enregistrement.py YOUR-FILE.mkv --resolution 1920x1080 --ips 30 --duree-min 19 --langue en
```

The checker script must print “PASSED.” A failure on `--ips` almost always means that the frame rate was left at 60 in **Settings › Video**.

**Manual check, without Python (macOS):** record setup (a) in hybrid MOV or convert your MKV to MP4 (QuickTime Player does not open MKV). Open the file in QuickTime Player, then choose **Window › Show Movie Inspector**. Check **Resolution** (1920 × 1080), **Video Format** (H.264 or HEVC) and, after expanding **Video Details**, **Encoded FPS** (30). Test carried out with QuickTime Player 10.5, macOS 26.6.2. On Windows and Linux, the VLC player shows this information (**Tools › Media Information**, according to the VLC documentation).

---

## Exercise 8.2 — Your computer's encoders

The list depends on the computer and the graphics card. On the author's Mac, it contains: AOM AV1, the Apple VT H264, HEVC and ProRes software encoders, the Apple VT H264, HEVC and ProRes hardware encoders, and x264.

| Encoder | Software or hardware | Codec |
|---|---|---|
| x264 | software | H.264 |
| AOM AV1 | software | AV1 |
| Apple VT H264 / HEVC / ProRes Software Encoder | software | H.264 / HEVC / ProRes |
| Apple VT H264 / HEVC / ProRes Hardware Encoder | hardware | H.264 / HEVC / ProRes |

For Windows and Linux, according to the documentation: NVENC (NVIDIA), AMF (AMD), Quick Sync (Intel) and VA-API are hardware encoders; x264 is software.

**Example of a completed table** (at the same bitrate, CBR 8 Mb/s, 1080p30, 20 s):

| Encoder | CPU load | MB per minute |
|---|---|---|
| x264 (veryfast) | 7.6% in **Stats** (0.9 core) | 61.1 |
| Apple VT H264 Hardware Encoder | 5.2% in **Stats** (0.6 core) | 59.8 |

**Reasoned choice:** at almost the same size, the hardware encoder puts less load on the processor. Keep it for recording while another application is working. x264 remains a good choice on a powerful computer, or if you want exactly the same settings on Windows, macOS and Linux.

Note: the Apple VT H264 *software* encoder only offers ABR mode in **Rate Control**. If you cannot find CBR in the list, that is normal.

---

## Exercise 8.3 — Diagnose an encoding overload

**During the failure** (x264, “veryslow” preset, 60 fps, CBR 8 Mb/s): in our test, the **Skipped frames due to encoding lag** line reached 27% (326 frames out of 1,211). The **Stats** window, observed during another test with the same settings, showed 29.5% in red, with the CPU at 80%. The **Frames missed due to rendering lag** line stayed at 0: so it is not the drawing of the scene that is the bottleneck, it is the encoder.

**Fix:** set the x264 preset back to “veryfast” (the default value). With the same 60 fps and the same bitrate, our control test gives 0 skipped frames out of 1,211. Other fixes work too: a hardware encoder, or 30 frames per second.

**If the failure does not happen:** your processor is powerful enough for “veryslow” at 60 fps, which is good news. To cause the failure anyway, increase the load: a larger base and output resolution (2560 × 1440, for example), or the “placebo” preset.

**Why 27% here and 29.5% in the figure?** These are two separate tests with the same settings, and the counter is cumulative from the start of the recording: it changes from one test to the next and depending on when you read it (`GetStats` right after the figure was captured: 365 out of 1,262, that is 28.9%). All that matters is a non-zero percentage and the line that reports it.

**Success criterion:** the exact name of the line that showed the failure, “Skipped frames due to encoding lag,” a non-zero percentage during the failure, then 0 after the fix. If your computer skipped no frames even in “veryslow,” the exercise is passed as long as you named the right line and saw that it stayed at 0: a computer more powerful than ours is not a failure.

---

## Project 5 — Voice and music on separate tracks

**Expected result from `verifier_pistes.py`:**

```
Pistes vidéo : 1  |  pistes audio : 3
  piste 1 (mixage  ) codec aac    niveau RMS -21.2 dBFS  → audible
  piste 2 (voix    ) codec aac    niveau RMS -27.8 dBFS  → audible
  piste 3 (musique ) codec aac    niveau RMS -22.3 dBFS  → audible
  corrélation pistes 2 et 3 : 0.0
RÉUSSI : trois pistes audibles et distinctes.
```

(Actual output from the author's test, with the script's French messages; the first line, which gives the file name, is omitted. With `--langue en`, the same lines are printed in English: “audible,” “PASSED: three audible, distinct tracks.”)

In our test, starting from a fresh configuration and the “CH08 Pistes séparées (x264)” profile (the test profile, with its French name; the companion's equivalent in English is “Step by Step — Separate tracks (x264)”), the levels were: track 1 (mix) −21.2 dBFS, track 2 (voice) −27.8 dBFS, track 3 (music) −22.3 dBFS. The correlation between tracks 2 and 3 was 0.0, which shows that they are indeed different.

**If the checker script rejects the file:**

The checker script prints “NEEDS REVIEW:” followed by the reason:

| Start of the message | Likely cause | Fix |
|---|---|---|
| “1 audio track(s) instead of 3” | Tracks 2 and 3 not checked in the **Recording** tab, or Simple output mode | Advanced mode; check tracks 1, 2 and 3 |
| “track 2 is silent” (or 3) | The source is not assigned to that track | **Advanced Audio Properties**, **Tracks** column |
| “tracks 2 and 3 look identical” | The voice and the music are assigned to the same tracks | Voice on 1 and 2; music on 1 and 3 |
| “track 1 is quieter than an isolated track” | A source is missing from the mix | Check track 1 for both sources |

**Manual check, without Python:** open the MKV in VLC (free, macOS, Windows and Linux). The **Audio** menu should offer three tracks (under “Audio Track” › Track 1, 2 and 3 in our test, with VLC 3.0.20 in English on macOS). Play each track in turn: track 1 contains voice and music, track 2 the voice alone, track 3 the music alone. QuickTime Player is not suitable here: it does not open MKV and its inspector details only one audio track.

**Variant with your own microphone:** the expected result is the same. If track 2 is reported as silent, speak during the recording and check the microphone's audio meter in the mixer. Recordings that contain your voice stay on your computer: do not publish them unintentionally.
