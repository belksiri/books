# Chapter 3 — Answer keys

Answer keys for Exercises 3.1 to 3.3 and for the project in Chapter 3 (“Your first recording in twenty minutes”). CC BY 4.0 license.

The figures quoted were measured on the author's computer: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. **Your figures will be different** (file size, encoder): that is normal.

---

## Project 1 — Your first recorded demo

**Author's result:** a 59.9 s `.mov` file; 1920 × 1080, 30 frames per second, H.264; one audio track; 2.3 MB.

**Checking without Python:** open the file in QuickTime Player, then choose **Window › Show Movie Inspector**: a duration close to 1 min, one video track, one audio track. Listen: the demo voice is there.

**Checking with Python:**

```bash
python3 verifier_enregistrement.py YOUR-FILE.mov --duree-min 55 --langue en
```

| Finding | Likely cause | Fix |
|---|---|---|
| Black picture | Screen recording permission missing (Mac) | Chapter 2, then restart OBS |
| Silent file | Voice not started, or source muted | The voice's audio meter during the recording |
| Doubled audio | Screen capture not muted | Speaker icon of the screen capture in the mixer |
| Much shorter duration | Stopped too early, or a forgotten pause | Watch the duration in the status bar |

---

## Exercise 3.1 — Thirty checked seconds

**Criterion:** the file lasts 30 s to within one second, **not counting the pause**: the pause records nothing. In the author's test, 6 s of recording, about 23 s of pause and 6 s more produced a 12.0 s file.

```bash
python3 verifier_enregistrement.py YOUR-FILE.mov --duree-min 29 --langue en
```

If the file lasts well over 31 s, you probably counted the pause in the 30 seconds. If the inspector shows less than 29 s, you stopped too early.

---

## Exercise 3.2 — The missing dock

**The two ways:**

1. **Docks** menu, then click **Audio Mixer**: the check mark comes back, and so does the dock.
2. **Docks › Reset Docks** menu: the whole original layout comes back, mixer included. No confirmation is asked.

**Locking:** once **Lock Docks** is checked, a dock's title bar no longer lets you move or detach it. Resetting does not remove the lock: uncheck it yourself to rearrange your workspace.

**Success criterion:** you can name the two ways, and no dock moves once locked.

---

## Exercise 3.3 — Naming the areas

| Letter | Area | One thing you do there |
|---|---|---|
| A | Sources | Add a capture with **+**; hide a source with the eye icon |
| B | Controls | Start and stop the recording; open the settings |
| C | Preview | Check the picture; adjust the size of a source |
| D | Scene Transitions | Choose the effect used to go from one scene to another |
| E | Status bar | Read the recording duration and the CPU load |
| F | Scenes | Choose the active scene; add one |
| G | Audio Mixer | Read the audio meter; mute a source; set the volume |

If you missed an area, read the guided tour in Chapter 3 again. The layout is that of a fresh installation: if you have moved docks, yours may differ (**Docks › Reset Docks** menu).
