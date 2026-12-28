# Kapitel 8 – Lösungen

Lösungen der Übungen 8.1 bis 8.3 und des Projekts aus Kapitel 8 („Videoeinstellungen und hochwertige Aufnahmen“).

Die genannten Zahlen wurden auf dem Computer des Autors gemessen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, mit der Demoszene aus dem Begleitmaterial. **Ihre Zahlen werden abweichen**: Das ist normal. Entscheidend sind die Überlegung und die Prüfungen.

---

## Übung 8.1 – Drei Videos, drei Einstellungen

Keine Antwort ist die einzig richtige. Hier eine vernünftige Lösung und ihre Begründung.

| | (a) Tutorial zu einer Tabellenkalkulation, 20 min | (b) Schnelles Videospiel | (c) Interview, das sich nicht wiederholen lässt |
|---|---|---|---|
| Auflösung | Basis = Ausgabe = Auflösung des genutzten Bildschirms (oft 1920 × 1080) | 1920 × 1080; 1280 × 720, wenn der Computer an seine Grenzen kommt | 1920 × 1080 |
| Bilder pro Sekunde | 30 | 60 | 30 |
| Encoder | Hardware, falls vorhanden, sonst x264 | Hardware: Der Prozessor ist schon durch das Spiel ausgelastet | Hardware, um Reserven zu behalten |
| Bitratenmodus | Konstante Qualität (x264 CRF 20, Apple Qualität 65) | Konstante Qualität oder hohe Bitrate, wenn der Platz knapp ist | Konstante Qualität |
| Format | MKV oder hybrides Format | MKV oder hybrides Format | MKV oder hybrides Format; Stimmen auf getrennten Spuren |

**Erwartete Begründungen, ein Satz pro Entscheidung:**

- **(a)** Der Text einer Tabelle muss scharf bleiben: Man verringert die Ausgabeauflösung nicht. 30 Bilder pro Sekunde genügen für Mausbewegungen. Konstante Qualität spart Platz, wenn sich das Bild wenig ändert: In unserer Szene ergibt x264 CRF 20 42 MB pro Minute gegenüber 61 bei CBR mit 8 Mbit/s.
- **(b)** Schnelle Bewegung verlangt 60 Bilder pro Sekunde. Ein Hardware-Encoder lässt den Prozessor dem Spiel: Auf unserem Mac verbraucht der Apple-Hardware-Encoder bei 60 FPS etwa 0,6 Kerne, gegenüber 1,2 bei x264.
- **(c)** Eine verlorene Datei lässt sich nicht nachholen. Man wählt also MKV, das Format, das unsere harten Abbrüche am besten überstanden hat (38 von 40 s gerettet, selbst wenn auch das schreibende Programm abbricht), prüft vor dem Start den Speicherplatz (Kapitel 8, „Speicherplatz einplanen“) und macht einen Test von 20 Sekunden. Mit getrennten Spuren lässt sich jede Stimme im Schnitt korrigieren.

**Prüfung des Erfolgskriteriums (Einstellung a):**

```bash
python3 verifier_enregistrement.py VOTRE-FICHIER.mkv --resolution 1920x1080 --ips 30 --duree-min 19 --langue de
```

Das Prüfskript muss „BESTANDEN“ anzeigen. Ein Fehlschlag bei `--ips` weist fast immer auf eine Bildrate hin, die in **Einstellungen › Video** auf 60 geblieben ist.

**Prüfung von Hand, ohne Python (macOS):** Nehmen Sie die Einstellung (a) als hybrides MOV auf oder wandeln Sie Ihr MKV in MP4 um (QuickTime Player öffnet kein MKV). Öffnen Sie die Datei in QuickTime Player und dann **Fenster › Filminformationen einblenden**. Prüfen Sie **Auflösung** (1920 × 1080), **Videoformat** (H.264 oder HEVC) und, nachdem Sie **Videodetails** aufgeklappt haben, **Codierte FPS** (30). Test mit QuickTime Player 10.5, macOS 26.6.2. Unter Windows und Linux zeigt der Player VLC diese Angaben an (**Werkzeuge › Medieninformationen**, laut Dokumentation von VLC).

---

## Übung 8.2 – Die Encoder Ihres Computers

Die Liste hängt vom Computer und von der Grafikkarte ab. Auf dem Mac des Autors enthält sie: AOM AV1, den Apple-VT-Softwarekodierer für H264, HEVC und ProRes, den Apple-VT-Hardwarekodierer für H264, HEVC und ProRes sowie x264.

| Encoder | Software oder Hardware | Codec |
|---|---|---|
| x264 | Software | H.264 |
| AOM AV1 | Software | AV1 |
| Apple-VT-H264-Softwarekodierer / HEVC / ProRes | Software | H.264 / HEVC / ProRes |
| Apple-VT-H264-Hardwarekodierer / HEVC / ProRes | Hardware | H.264 / HEVC / ProRes |

Für Windows und Linux laut Dokumentation: NVENC (NVIDIA), AMF (AMD), Quick Sync (Intel) und VA-API sind Hardware-Encoder, x264 ist ein Software-Encoder.

**Beispiel für eine ausgefüllte Tabelle** (bei gleicher Bitrate, CBR 8 Mbit/s, 1080p30, 20 s):

| Encoder | Prozessorauslastung | MB pro Minute |
|---|---|---|
| x264 (veryfast) | 7,6 % in **Statistiken** (0,9 Kerne) | 61,1 |
| Apple-VT-H264-Hardwarekodierer | 5,2 % in **Statistiken** (0,6 Kerne) | 59,8 |

**Begründete Wahl:** Bei fast gleicher Größe belastet der Hardware-Encoder den Prozessor weniger. Man behält ihn, um aufzunehmen, während eine andere Anwendung arbeitet. x264 bleibt eine gute Wahl auf einem leistungsstarken Computer oder wenn man unter Windows, macOS und Linux genau dieselben Einstellungen haben möchte.

Hinweis: Der Apple-VT-H264-*Software*kodierer bietet unter **Qualitätsregulierungsmethode** nur den Modus ABR an. Wenn Sie CBR in der Liste nicht finden, ist das normal.

---

## Übung 8.3 – Eine überlastete Kodierung diagnostizieren

**Während der Störung** (x264, Voreinstellung „veryslow“, 60 FPS, CBR 8 Mbit/s): In unserem Test erreichte die Zeile **Übersprungene Frames durch Kodierungsverzögerung** 27 % (326 von 1.211 Bildern). Das Fenster **Statistiken**, beobachtet während eines anderen Tests mit denselben Einstellungen, zeigte 29,5 % in Rot an, bei einer Prozessorauslastung von 80 %. Die Zeile **Ausgelassene Frames durch Renderverzögerung** blieb bei 0: Es klemmt also nicht beim Zeichnen der Szene, sondern beim Encoder.

**Korrektur:** Stellen Sie die x264-Voreinstellung wieder auf „veryfast“ (Standardwert). Mit denselben 60 FPS und derselben Bitrate ergibt unser Kontrolltest 0 übersprungene Bilder von 1.211. Andere Korrekturen funktionieren ebenfalls: ein Hardware-Encoder oder 30 Bilder pro Sekunde.

**Wenn die Störung nicht auftritt:** Ihr Prozessor ist leistungsstark genug für „veryslow“ bei 60 FPS, was eine gute Nachricht ist. Um die Störung trotzdem herbeizuführen, erhöhen Sie die Last: größere Basis- und Ausgabeauflösung (zum Beispiel 2560 × 1440) oder Voreinstellung „placebo“.

**Warum hier 27 % und in der Abbildung 29,5 %?** Es sind zwei getrennte Tests mit denselben Einstellungen, und der Zähler summiert sich seit Beginn der Aufnahme: Er ändert sich von einem Test zum anderen und je nach Zeitpunkt des Ablesens (`GetStats` direkt nach der Aufnahme der Abbildung: 365 von 1.262, also 28,9 %). Es zählen nur ein Prozentsatz ungleich null und die Zeile, die ihn meldet.

**Erfolgskriterium:** der genaue Name der Zeile, die die Störung angezeigt hat, „Übersprungene Frames durch Kodierungsverzögerung“, ein Prozentsatz ungleich null während der Störung, dann 0 nach der Korrektur. Hat Ihr Computer selbst bei „veryslow“ kein Bild übersprungen, ist die Übung bestanden, sobald Sie die richtige Zeile genannt und festgestellt haben, dass sie bei 0 blieb: Ein Computer, der leistungsstärker ist als unserer, ist kein Misserfolg.

---

## Projekt 5 – Stimme und Musik auf getrennten Spuren

**Erwartetes Ergebnis von `verifier_pistes.py`:**

```
Pistes vidéo : 1  |  pistes audio : 3
  piste 1 (mixage  ) codec aac    niveau RMS -21.2 dBFS  → audible
  piste 2 (voix    ) codec aac    niveau RMS -27.8 dBFS  → audible
  piste 3 (musique ) codec aac    niveau RMS -22.3 dBFS  → audible
  corrélation pistes 2 et 3 : 0.0
RÉUSSI : trois pistes audibles et distinctes.
```

(Tatsächliche Ausgabe aus dem Test des Autors, auf Französisch; die erste Zeile, die den Dateinamen nennt, ist weggelassen. Mit `--langue de` erscheinen dieselben Zeilen auf Deutsch: „hörbar“, „BESTANDEN: drei hörbare, verschiedene Spuren.“)

In unserem Test, ausgehend von einer frischen Konfiguration und dem Profil „CH08 Pistes séparées (x264)“, lagen die Pegel bei: Spur 1 (Mischung) −21,2 dBFS, Spur 2 (Stimme) −27,8 dBFS, Spur 3 (Musik) −22,3 dBFS. Die Korrelation zwischen den Spuren 2 und 3 betrug 0,0, was zeigt, dass sie sich tatsächlich unterscheiden.

**Wenn das Prüfskript die Datei ablehnt:**

Das Prüfskript zeigt „PRÜFEN:“ an, gefolgt vom Grund:

| Anfang der Meldung | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| „1 Audiospur(en) statt 3“ | Spuren 2 und 3 in der Registerkarte **Aufnahme** nicht angehakt, oder Ausgabemodus Einfach | Modus Erweitert; haken Sie die Spuren 1, 2 und 3 an |
| „Spur 2 ist stumm“ (oder 3) | Die Quelle ist dieser Spur nicht zugeordnet | **Erweiterte Audioeigenschaften**, Spalte **Spuren** |
| „Die Spuren 2 und 3 scheinen identisch“ | Stimme und Musik sind denselben Spuren zugeordnet | Stimme auf 1 und 2; Musik auf 1 und 3 |
| „Spur 1 ist leiser als eine Einzelspur“ | Eine Quelle fehlt in der Mischung | Haken Sie Spur 1 für beide Quellen an |

**Prüfung von Hand, ohne Python:** Öffnen Sie das MKV in VLC (kostenlos, macOS, Windows und Linux). Das Menü **Audio** muss drei Spuren anbieten („Audio Track“ › Track 1, 2 und 3 in unserem Test, VLC 3.0.20 auf Englisch unter macOS). Wählen Sie beim Abspielen jede Spur: Spur 1 enthält Stimme und Musik, Spur 2 nur die Stimme, Spur 3 nur die Musik. QuickTime Player eignet sich hier nicht: Er öffnet kein MKV, und seine Filminformationen zeigen nur eine Audiospur im Detail.

**Variante mit Ihrem Mikrofon:** Das erwartete Ergebnis ist dasselbe. Wird Spur 2 als stumm gemeldet, sprechen Sie während der Aufnahme und prüfen Sie die Pegelanzeige des Mikrofons im Audiomixer. Aufnahmen mit Ihrer Stimme bleiben bei Ihnen: Veröffentlichen Sie sie nicht ungewollt.
