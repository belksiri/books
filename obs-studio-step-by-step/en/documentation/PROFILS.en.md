# The companion profiles

Nine profiles, in `profils/en/`: only their names change from one language to another. Import a profile's **folder**
(**Profile › Import...** menu), then choose it from the **Profile** menu.

These are starting points measured on macOS (Apple silicon), not universal settings: always check the first
file (`scripts/verifier_enregistrement.py --langue en`). The **x264** variants exist on Windows, macOS and Linux; the
**Apple** variants only work on a Mac. No profile contains a recording folder or a real stream key.

## Step by Step — Tutorial 1080p30 (x264)

Folder: `PAP_Tutoriel_1080p30_x264`. Chapters: 03, 08, 11.

| Setting | Value |
|---|---|
| Purpose | Software demo, slideshow, calm screen capture |
| Systems | Windows, macOS, Linux |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Advanced |
| Recording encoder | x264 (software), preset veryfast |
| Rate control | CRF 20; keyframe every 2 s |
| Format | Matroska (.mkv) |
| Audio tracks recorded | 1 |
| Hardware | a recent processor; x264 favors quality over processor load |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |

## Step by Step — Tutorial 1080p30 (Apple)

Folder: `PAP_Tutoriel_1080p30_Apple`. Chapters: 03, 08, 11.

| Setting | Value |
|---|---|
| Purpose | Same use, with the Mac's hardware encoder: spares the processor |
| Systems | macOS |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Advanced |
| Recording encoder | Apple VT H264 (hardware) |
| Rate control | quality 65 (CRF); keyframe every 2 s |
| Format | Hybrid MOV (.mov) |
| Audio tracks recorded | 1 |
| Hardware | a Mac with Apple silicon (tried); a recent Intel Mac should be fine |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |
| Without a Mac | `PAP_Tutoriel_1080p30_x264` |

## Step by Step — Motion 1080p60 (Apple)

Folder: `PAP_Mouvement_1080p60_Apple`. Chapters: 08.

| Setting | Value |
|---|---|
| Purpose | Fast motion (game, continuous scrolling): 60 frames per second |
| Systems | macOS |
| Resolution, frame rate | 1920 × 1080, 60 fps |
| Output mode | Advanced |
| Recording encoder | Apple VT H264 (hardware) |
| Rate control | CBR 8000 kbit/s; keyframe every 2 s |
| Format | Hybrid MOV (.mov) |
| Audio tracks recorded | 1 |
| Hardware | a Mac with Apple silicon (tried); a recent Intel Mac should be fine |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |
| Without a Mac | `PAP_Mouvement_1080p60_x264` |

## Step by Step — Motion 1080p60 (x264)

Folder: `PAP_Mouvement_1080p60_x264`. Chapters: 08.

| Setting | Value |
|---|---|
| Purpose | Fast motion without a hardware encoder; needs a powerful processor |
| Systems | Windows, macOS, Linux |
| Resolution, frame rate | 1920 × 1080, 60 fps |
| Output mode | Advanced |
| Recording encoder | x264 (software), preset veryfast |
| Rate control | CBR 8000 kbit/s; keyframe every 2 s |
| Format | Matroska (.mkv) |
| Audio tracks recorded | 1 |
| Hardware | a recent processor: x264 at 1080p60 is demanding (watch for dropped frames in the OBS status bar) |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |

## Step by Step — Separate tracks (x264)

Folder: `PAP_Pistes_separees_x264`. Chapters: 08.

| Setting | Value |
|---|---|
| Purpose | Project 5: mix, voice and music on three tracks |
| Systems | Windows, macOS, Linux |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Advanced |
| Recording encoder | x264 (software), preset veryfast |
| Rate control | CRF 20; keyframe every 2 s |
| Format | Matroska (.mkv) |
| Audio tracks recorded | 1, 2, 3 |
| Hardware | a recent processor; x264 favors quality over processor load |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |

## Step by Step — Show 4 tracks (Apple)

Folder: `PAP_Emission_4pistes_Apple`. Chapters: 16.

| Setting | Value |
|---|---|
| Purpose | Project 10: show recorded on four tracks (mix, presenter, guest, music) |
| Systems | macOS |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Advanced |
| Recording encoder | Apple VT H264 (hardware) |
| Rate control | CBR 8000 kbit/s; keyframe every 2 s |
| Format | Hybrid MOV (.mov) |
| Audio tracks recorded | 1, 2, 3, 4 |
| Hardware | a Mac with Apple silicon (tried); a recent Intel Mac should be fine |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |
| Without a Mac | `PAP_Emission_4pistes_x264` |

## Step by Step — Show 4 tracks (x264)

Folder: `PAP_Emission_4pistes_x264`. Chapters: 16.

| Setting | Value |
|---|---|
| Purpose | Project 10 without a hardware encoder |
| Systems | Windows, macOS, Linux |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Advanced |
| Recording encoder | x264 (software), preset veryfast |
| Rate control | CBR 8000 kbit/s; keyframe every 2 s |
| Format | Matroska (.mkv) |
| Audio tracks recorded | 1, 2, 3, 4 |
| Hardware | a recent processor: x264 at 1080p60 is demanding (watch for dropped frames in the OBS status bar) |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |

## Step by Step — Local live (Apple)

Folder: `PAP_Direct_local_Apple`. Chapters: 12, 13, 16.

| Setting | Value |
|---|---|
| Purpose | Project 8: rehearsal of a live stream to the book's local server, 4,000 kbit/s, Simple output mode |
| Systems | macOS |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Simple |
| Encoder | Apple H.264 (hardware) |
| Bitrate | 4000 kbit/s (video), 160 kbit/s (audio) |
| Recording | same quality as the stream, Hybrid MOV (.mov) |
| Service | Custom, `rtmp://127.0.0.1:1935/livre`, dummy key `livre-obs-test` |
| Hardware | a Mac with Apple silicon (tried); a recent Intel Mac should be fine |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording, no dropped frames |
| Without a Mac | `PAP_Direct_local_x264` |

## Step by Step — Local live (x264)

Folder: `PAP_Direct_local_x264`. Chapters: 12, 13, 16.

| Setting | Value |
|---|---|
| Purpose | Same rehearsal without a hardware encoder; Advanced output mode, to set a keyframe every 2 s |
| Systems | Windows, macOS, Linux |
| Resolution, frame rate | 1920 × 1080, 30 fps |
| Output mode | Advanced |
| Recording encoder | x264 (software), preset veryfast |
| Rate control | CRF 20; keyframe every 2 s |
| Format | Matroska (.mkv) |
| Audio tracks recorded | 1 |
| Live stream | x264 (software), CBR 4000 kbit/s, keyframe 2 s, audio 160 kbit/s |
| Service | Custom, `rtmp://127.0.0.1:1935/livre`, dummy key `livre-obs-test` |
| Hardware | a recent processor; x264 favors quality over processor load |
| Audio | the system's default audio encoder (AAC) |
| Test | passed on macOS (Mac with Apple silicon), OBS 33.0.3: recording and local live stream, no dropped frames |

## If an encoder is missing

If OBS reports a missing encoder, keep the profile and change only the encoder, in the “Output” tab of the settings:
x264 exists everywhere; on a PC, a hardware encoder (NVIDIA NVENC, AMD, Intel QuickSync) spares the processor
(according to the documentation). Then check the first file.
