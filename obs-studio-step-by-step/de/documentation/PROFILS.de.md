# Die Profile des Begleitmaterials

Neun Profile, in `profils/de/`: Nur ihr Name ändert sich von Sprache zu Sprache. Importieren Sie den **Ordner** eines Profils
(Menü **Profil › Importieren...**) und wählen Sie es dann im Menü **Profil**.

Es sind unter macOS (Apple Silicon) gemessene Ausgangspunkte, keine universellen Einstellungen: Prüfen Sie immer die erste
Datei (`scripts/verifier_enregistrement.py --langue de`). Die **x264**-Varianten gibt es unter Windows, macOS und Linux; die
**Apple**-Varianten funktionieren nur auf einem Mac. Kein Profil enthält einen Aufnahmeordner oder einen echten Streamschlüssel.

## Schritt für Schritt — Tutorial 1080p30 (x264)

Ordner: `PAP_Tutoriel_1080p30_x264`. Kapitel: 03, 08, 11.

| Einstellung | Wert |
|---|---|
| Zweck | Software-Vorführung, Diashow, ruhige Bildschirmaufnahme |
| Systeme | Windows, macOS, Linux |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | x264 (Software), Voreinstellung veryfast |
| Bitratensteuerung | CRF 20; Keyframe alle 2 s |
| Format | Matroska (.mkv) |
| Aufgenommene Audiospuren | 1 |
| Hardware | ein aktueller Prozessor; x264 schont eher die Qualität als den Prozessor |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |

## Schritt für Schritt — Tutorial 1080p30 (Apple)

Ordner: `PAP_Tutoriel_1080p30_Apple`. Kapitel: 03, 08, 11.

| Einstellung | Wert |
|---|---|
| Zweck | Gleiche Verwendung mit dem Hardware-Encoder des Mac: schont den Prozessor |
| Systeme | macOS |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | Apple VT H264 (Hardware) |
| Bitratensteuerung | Qualität 65 (CRF); Keyframe alle 2 s |
| Format | Hybrides MOV (.mov) |
| Aufgenommene Audiospuren | 1 |
| Hardware | ein Mac mit Apple-Chip (ausprobiert); ein neuerer Intel-Mac dürfte genügen |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |
| Ohne Mac | `PAP_Tutoriel_1080p30_x264` |

## Schritt für Schritt — Bewegung 1080p60 (Apple)

Ordner: `PAP_Mouvement_1080p60_Apple`. Kapitel: 08.

| Einstellung | Wert |
|---|---|
| Zweck | Schnelle Bewegung (Spiel, ständiges Scrollen): 60 Bilder pro Sekunde |
| Systeme | macOS |
| Auflösung, Bildrate | 1920 × 1080, 60 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | Apple VT H264 (Hardware) |
| Bitratensteuerung | CBR 8000 kbit/s; Keyframe alle 2 s |
| Format | Hybrides MOV (.mov) |
| Aufgenommene Audiospuren | 1 |
| Hardware | ein Mac mit Apple-Chip (ausprobiert); ein neuerer Intel-Mac dürfte genügen |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |
| Ohne Mac | `PAP_Mouvement_1080p60_x264` |

## Schritt für Schritt — Bewegung 1080p60 (x264)

Ordner: `PAP_Mouvement_1080p60_x264`. Kapitel: 08.

| Einstellung | Wert |
|---|---|
| Zweck | Schnelle Bewegung ohne Hardware-Encoder; braucht einen leistungsstarken Prozessor |
| Systeme | Windows, macOS, Linux |
| Auflösung, Bildrate | 1920 × 1080, 60 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | x264 (Software), Voreinstellung veryfast |
| Bitratensteuerung | CBR 8000 kbit/s; Keyframe alle 2 s |
| Format | Matroska (.mkv) |
| Aufgenommene Audiospuren | 1 |
| Hardware | ein aktueller Prozessor: x264 in 1080p60 ist anspruchsvoll (achten Sie in der Statusleiste von OBS auf verlorene Frames) |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |

## Schritt für Schritt — Getrennte Spuren (x264)

Ordner: `PAP_Pistes_separees_x264`. Kapitel: 08.

| Einstellung | Wert |
|---|---|
| Zweck | Projekt 5: Mischung, Stimme und Musik auf drei Spuren |
| Systeme | Windows, macOS, Linux |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | x264 (Software), Voreinstellung veryfast |
| Bitratensteuerung | CRF 20; Keyframe alle 2 s |
| Format | Matroska (.mkv) |
| Aufgenommene Audiospuren | 1, 2, 3 |
| Hardware | ein aktueller Prozessor; x264 schont eher die Qualität als den Prozessor |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |

## Schritt für Schritt — Sendung 4 Spuren (Apple)

Ordner: `PAP_Emission_4pistes_Apple`. Kapitel: 16.

| Einstellung | Wert |
|---|---|
| Zweck | Projekt 10: Sendung auf vier Spuren aufgenommen (Mischung, Moderatorin, Gast, Musik) |
| Systeme | macOS |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | Apple VT H264 (Hardware) |
| Bitratensteuerung | CBR 8000 kbit/s; Keyframe alle 2 s |
| Format | Hybrides MOV (.mov) |
| Aufgenommene Audiospuren | 1, 2, 3, 4 |
| Hardware | ein Mac mit Apple-Chip (ausprobiert); ein neuerer Intel-Mac dürfte genügen |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |
| Ohne Mac | `PAP_Emission_4pistes_x264` |

## Schritt für Schritt — Sendung 4 Spuren (x264)

Ordner: `PAP_Emission_4pistes_x264`. Kapitel: 16.

| Einstellung | Wert |
|---|---|
| Zweck | Projekt 10 ohne Hardware-Encoder |
| Systeme | Windows, macOS, Linux |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | x264 (Software), Voreinstellung veryfast |
| Bitratensteuerung | CBR 8000 kbit/s; Keyframe alle 2 s |
| Format | Matroska (.mkv) |
| Aufgenommene Audiospuren | 1, 2, 3, 4 |
| Hardware | ein aktueller Prozessor: x264 in 1080p60 ist anspruchsvoll (achten Sie in der Statusleiste von OBS auf verlorene Frames) |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |

## Schritt für Schritt — Lokaler Livestream (Apple)

Ordner: `PAP_Direct_local_Apple`. Kapitel: 12, 13, 16.

| Einstellung | Wert |
|---|---|
| Zweck | Projekt 8: Probe eines Livestreams zum lokalen Server des Buchs, 4.000 kbit/s, Ausgabemodus Einfach |
| Systeme | macOS |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Einfach |
| Encoder | Apple H.264 (Hardware) |
| Bitrate | 4000 kbit/s (Video), 160 kbit/s (Audio) |
| Aufnahme | gleiche Qualität wie der Stream, Hybrides MOV (.mov) |
| Dienst | Benutzerdefiniert, `rtmp://127.0.0.1:1935/livre`, fiktiver Schlüssel `livre-obs-test` |
| Hardware | ein Mac mit Apple-Chip (ausprobiert); ein neuerer Intel-Mac dürfte genügen |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme, keine verlorenen Frames |
| Ohne Mac | `PAP_Direct_local_x264` |

## Schritt für Schritt — Lokaler Livestream (x264)

Ordner: `PAP_Direct_local_x264`. Kapitel: 12, 13, 16.

| Einstellung | Wert |
|---|---|
| Zweck | Gleiche Probe ohne Hardware-Encoder; Ausgabemodus Erweitert, um alle 2 s einen Keyframe festzulegen |
| Systeme | Windows, macOS, Linux |
| Auflösung, Bildrate | 1920 × 1080, 30 FPS |
| Ausgabemodus | Erweitert |
| Aufnahme-Encoder | x264 (Software), Voreinstellung veryfast |
| Bitratensteuerung | CRF 20; Keyframe alle 2 s |
| Format | Matroska (.mkv) |
| Aufgenommene Audiospuren | 1 |
| Livestream | x264 (Software), CBR 4000 kbit/s, Keyframe 2 s, Audio 160 kbit/s |
| Dienst | Benutzerdefiniert, `rtmp://127.0.0.1:1935/livre`, fiktiver Schlüssel `livre-obs-test` |
| Hardware | ein aktueller Prozessor; x264 schont eher die Qualität als den Prozessor |
| Audio | Standard-Audioencoder des Systems (AAC) |
| Test | bestanden unter macOS (Mac mit Apple-Chip), OBS 33.0.3: Aufnahme und lokaler Livestream, keine verlorenen Frames |

## Wenn ein Encoder fehlt

Meldet OBS einen fehlenden Encoder, behalten Sie das Profil und ändern Sie nur den Encoder im Reiter „Ausgabe“ der Einstellungen:
x264 gibt es überall; auf einem PC schont ein Hardware-Encoder (NVIDIA NVENC, AMD, Intel QuickSync) den Prozessor
(laut Dokumentation). Prüfen Sie dann die erste Datei.
