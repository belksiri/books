# Live-stream rehearsal sheet (Chapter 12, Project 8)

CC BY 4.0 license. One sheet per rehearsal. Rehearse **locally** (MediaMTX on `127.0.0.1`) or in a private live stream: never in front of an audience.

Date: ............ Computer: ............................ Connection: cable ☐ Wi-Fi ☐

## 1. Before going live

| ✓ | Item | Notes |
|---|---|---|
| ☐ | Network cable rather than Wi-Fi, if possible | |
| ☐ | Backups, syncing and downloads paused | |
| ☐ | Computer plugged in; no sleep and no screen lock during the stream | |
| ☐ | Notifications off, private windows closed | |
| ☐ | Waiting and end scenes ready; microphone checked | |
| ☐ | Stats open; key never on screen | |

## 2. Settings

| Setting | Value chosen |
|---|---|
| Server (local: `rtmp://127.0.0.1:1935/livre`) | |
| Encoder, video bitrate (kb/s) | |
| Audio bitrate (kb/s) | |
| Measured upload speed × 0.75 (kb/s) | |
| Resolution, frames per second | |
| Keyframe interval | 2 s |

Never copy the stream key onto this sheet.

## 3. Measurements during the stream

| Measurement | Where to read it | Our test | Your value |
|---|---|---|---|
| Received bitrate (kb/s) | `verifier_direct.py`, “débit vidéo réel” line (actual video bitrate) | 4,001 | |
| Keyframes (s) | `verifier_direct.py`, “intervalle images clés” (keyframe interval) | 1.97 at most | |
| Latency (s) | clock in OBS and in the player, side by side | 1.61 | |
| Missed frames (rendering) | Stats | 1 | |
| Skipped frames (encoding) | Stats | 0 | |
| Dropped frames (network) | Stats | 0 out of 9,024 | |
| Checker script verdict | `verifier_direct.py --langue en` | PASSED | |

## 4. Outage and reconnection

| Question | Our test | Your observation |
|---|---|---|
| Status bar message during the outage | “Disconnected, reconnecting…” | |
| Time to resume after the server restarts | 0.3 s | |
| Does the viewer receive the stream again? | yes, checker script PASSED | |
| OBS log line that confirms the connection | present | |

## 5. Review

| ✓ | Item |
|---|---|
| ☐ | Started on the waiting screen, ended on the end scene |
| ☐ | No dropped frames, or cause found (network, encoder, rendering) |
| ☐ | Recording plays, picture and sound |
| ☐ | No personal data or key on screen |

To fix before the real live stream: ...................................................................
