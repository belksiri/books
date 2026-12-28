# Kapitel 12 – Lösungen

Lösungen der Übung 12.1 und des Projekts 8 („Sicher live streamen“). Lizenz CC BY 4.0. Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, Server MediaMTX 1.23.0 auf `127.0.0.1` (lokale Schleife, kein externes Netzwerk). Es wurde kein öffentlicher Livestream durchgeführt; der verwendete Schlüssel, `livre-obs-test`, ist fiktiv.

---

## Übung 12.1 – Drei Bitraten, ein Urteil

**Einstellungen:** Ausgabemodus Einfach, Hardware-Encoder (Apple VT H264), Ton 160 kbit/s, 1920 × 1080 bei 30 FPS; Server `rtmp://127.0.0.1:1935/livre`. Für jede Bitrate eine Minute Livestream, dann:

```
python3 verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --debit MIN MAX --langue de
```

mit MIN und MAX bei ± 15 % der angeforderten Bitrate.

| Angeforderte Bitrate | Grenzen (± 15 %) | Empfangene Bitrate | Keyframes | Verlorene Frames | Urteil |
|---|---|---|---|---|---|
| 2.500 kbit/s | 2.125 – 2.875 | 2.503 kbit/s | höchstens 1,97 s | 0 / 1.876 | RÉUSSI (bestanden) |
| 4.000 kbit/s | 3.400 – 4.600 | 3.982 kbit/s | höchstens 1,97 s | 0 / 1.874 | RÉUSSI (bestanden) |
| 6.000 kbit/s | 5.100 – 6.900 | 6.000 kbit/s | höchstens 1,96 s | 0 / 1.876 | RÉUSSI (bestanden) |

In der lokalen Schleife begrenzt das „Netzwerk“ nichts: Alle drei Bitraten kommen durch. Bei einer echten Verbindung entscheidet die Upload-Bandbreite.

**Die Rechnung für 5.000 kbit/s Upload:**

- 75 % von 5.000 = **3.750 kbit/s** insgesamt, Ton eingeschlossen;
- Ton: 160 kbit/s → Video: 3.750 − 160 = 3.590 kbit/s;
- gerundete Wahl: **3.500 kbit/s Video** + 160 Ton = 3.660 kbit/s. Das liegt unter der Grenze.

Stellen Sie die Ausgabe mit 3.500 kbit/s auf **720p bei 30 FPS** ein: Das liegt über dem Minimum von YouTube für diese Auflösung (3.000) und über der von Twitch empfohlenen Bitrate (3.000). 1080p verlangt mindestens 4.500 bis 5.000 kbit/s (Bitratentabelle im Kapitel, ⚑ auf der Plattform erneut zu prüfen).

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| „tatsächliche Videobitrate“ NEIN (französische Ausgabe: „débit vidéo réel“ NON), sehr niedrig | Fast unbewegte Szene: Der Encoder spart | Normal bei einem unbewegten Bild; messen Sie mit einer bewegten Szene |
| „Keyframe-Abstand“ NEIN (französische Ausgabe: „intervalle images clés“ NON) (8 s) | Benutzerdefinierter Server + x264 im Ausgabemodus Einfach | Hardware-Encoder oder Modus Erweitert mit einem Intervall von 2 s |
| „Verbindung“ NEIN (französische Ausgabe: „connexion“ NON) | MediaMTX nicht gestartet oder anderer Schlüssel | Starten Sie den Server; derselbe Schlüssel in OBS und in der Adresse |

---

## Projekt 8 – Generalprobe eines Livestreams im lokalen Netz

**Lösung:** die Sammlung `collections/de/ch12-projet-08-diffuser.json` („Warteschirm“, „Live — Probe“, „Ende der Sendung“). Wählen Sie in „Uhr“ das Fenster von `horloge.py`.

**Vom Autor ausgefülltes Probenblatt** (dritter Durchgang):

| Messung | Wert |
|---|---|
| Dauer des Livestreams | 300,8 s |
| Frames gesendet, verloren | 9.024, **0** |
| Ausgelassene Frames (Rendering), übersprungene (Kodierung) | 1, 0 |
| Mittlere Bitrate (Statistiken von OBS) | 4.173 kbit/s |
| Prüfskript, 280 s | RÉUSSI (bestanden): h264 1920 × 1080, 29,99 FPS, 4.001 kbit/s, Keyframes höchstens 1,97 s, keine Lücke, Ton AAC 160 kbit/s |
| Latenz (Median aus 7 Ablesungen) | 1,61 s (von 1,58 bis 1,64 s) |
| Unterbrechung: Server neu gestartet nach | 10,1 s |
| Wiederaufnahme des Livestreams | 0,3 s nach dem Neustart; Prüfskript RÉUSSI (bestanden) über 15 s |
| Aufgenommene Datei | 335 s, Bild und Ton |

**Auszug aus dem Log von OBS während der Unterbrechung** (gekürzt):

```
Disconnected from rtmp://…/livre
Output 'simple_stream': Reconnecting in 2.00 seconds..
Connection to rtmp://…/livre failed: -2
Output 'simple_stream': Reconnecting in 3.01 seconds..
Output 'simple_stream': Reconnecting in 4.54 seconds..
Connection to rtmp://…/livre failed: -2
Connection to rtmp://…/livre (127.0.0.1) successful
```

Der Code −2 bedeutet „Verbindung nicht möglich“: Der Server war gestoppt. Das ist während der Unterbrechung zu erwarten.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Das Prüfskript lehnt das Ende ab | Unterbrechung während der Schlussszene, ohne Ton | Unterbrechen Sie während „Live — Probe“ |
| Endloses „Erneut verbinden“ | Server nicht neu gestartet oder Adresse geändert | Starten Sie MediaMTX mit derselben Einstellungsdatei neu |
| Latenz nicht ablesbar | Uhr im Player verdeckt oder zu klein | Vergrößern Sie das Fenster des Players; Uhr groß |
| Uhr in OBS schwarz | Fenster nicht gewählt oder Bildschirm gesperrt | Eigenschaften von „Uhr“; sperren Sie den Bildschirm nicht |
