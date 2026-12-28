# Chapter 14 — Answer keys

Answer keys for Exercises 14.1 and 14.2 and for Project 9 (“Plugins and automation with WebSocket and Python”). Texts under the CC BY 4.0 license; scripts under the MIT license (header of each file). Measurements: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, obs-websocket 5.7.6, Python 3.12, websockets 17.4.

WebSocket server password: never in a file. The scripts read it from the `OBS_WS_PASSWORD` variable (section 14.4).

---

## Exercise 14.1 — Evaluate a plugin before installing it

Checklist completed for Advanced Scene Switcher, **without installing it**. Pages consulted on December 25, 2026. A checklist is dated: redo it before any installation.

| Criterion | What we noted | Source | Warning sign? |
|---|---|---|---|
| Source | Resource page on the OBS forum (`obsproject.com/forum/resources/advanced-scene-switcher.395/`) and the author's repository (`github.com/WarmUpTill/SceneSwitcher`), linked to each other | forum, repository | no |
| License | GPL-2.0 (`LICENSE` file in the repository) | repository | no |
| Maintenance | Version 1.37.2 of November 1, 2026, marked “Latest” | releases page, forum | no |
| Compatibility | Minimum OBS version: 31.1.1. “Universal” macOS package (Apple silicon and Intel). Windows x64: installer; separate archives for OBS 32 and earlier. Linux x86_64: Ubuntu 24.04 and 26.04, or Flatpak | releases page, forum, “Installation” wiki page | no, for OBS 33.0.3 on macOS |
| Uninstallation | No published procedure: neither in the README, nor on the “Installation” wiki page, nor on the wiki's home page | README, wiki | **yes, minor** |

**Conclusion:** can be installed on the book's configuration, on one condition. Before installing, note where the `.pkg` installer puts the plugin. On macOS, it is the plugins folder described in section 14.2. Deleting that folder uninstalls the plugin. Do this with OBS closed, then restart OBS in Safe Mode to check that it starts without it.

**What the answer key does not say:** the plugin was not installed. How it works, its effect on performance and the quality of its translations are known only from its documentation.

**Accepted variants:** any plugin, as long as each row carries a dated piece of information and its source. “Wait” is a good conclusion, for example if the latest version is more than a year old, or if your OBS version is not listed.

---

## Exercise 14.2 — Monitor a recording

**Answer key:** `corriges/CH14/en/exr1402_surveiller.py` (28 lines, MIT license). The principle:

1. `GetRecordStatus`: if no recording is in progress, the program writes “Aucun enregistrement en cours.” (no recording in progress) and exits (code 1).
2. It keeps the `GetStats` counters from when it started.
3. Every 5 s, it displays `outputTimecode` and the frames lost **since it started**, at rendering and at encoding, as the difference from the starting counters.
4. It stops when `outputActive` becomes false, writing “Enregistrement arrêté.” (recording stopped).

**Author's test (passed):**

```
00:00:00  rendu 0  encodage 0
00:00:05  rendu 0  encodage 0
00:00:10  rendu 0  encodage 0
Enregistrement arrêté.
```

(The script's messages are in French: “rendu” = rendering, “encodage” = encoding.)

With no recording in progress, the program wrote “Aucun enregistrement en cours.” to standard error, with exit code 1.

| Finding | Likely cause | Fix |
|---|---|---|
| The counters show thousands of frames from the start | Total values since OBS was launched | Subtract the values noted when the program started |
| The program never stops | It does not read `outputActive` again | Read `GetRecordStatus` again on each loop |
| “Connexion refusée” (connection refused) | `OBS_WS_PASSWORD` variable missing | `read -s` then `export` in the same Terminal window |

---

## Project 9 — An automated recording with a report

**Answer key:** `corriges/CH14/en/prj09_enregistrement.py`. The reader's script, `automatisation/en/prj09_enregistrement.py`, has three “TO COMPLETE” lines (“À COMPLÉTER” in the French version).

**Author's check (T-PRJ09, passed):** the “Step by Step — Automate” collection was loaded in each of the five languages of the companion files, with the OBS interface in the same language. `python -m pytest tests -v` returned “3 passed” in every language, and the duration in the report was between 28.03 and 28.08 s.

An excerpt of a report and the output of `verifier_rapport.py` appear in the chapter (section 14.8). The report never contains the full path of the video.

**The reader's script run without being completed** (same test, in French): the program stopped after 38 s, with exit code 1 and the message “L'enregistrement n'a pas changé d'état à temps.” (the recording did not change state in time). Five seconds later, no recording was active: the safety net did its job. This message comes from the “À COMPLÉTER (3)” line: without `StopRecord`, the recording does not stop, and the program stops it itself before exiting.
