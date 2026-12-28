# Kapitel 16 – Lösung des Projekts 10

Lösung des Projekts 10 („Abschlussprojekt: eine vollständige Sendung produzieren“). Lizenz CC BY 4.0. Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3; lokaler Server MediaMTX 1.23.0 auf 127.0.0.1, nie dem Internet ausgesetzt.

---

## Projekt 10 – Eine vollständige Sendung produzieren

**Lösung:** die Sammlung `collections/de/ch16-projet-10-emission.json` („Schritt für Schritt — Sendung“). Sie enthält sechs Szenen der Sendung, die die Szenen des Studios aus Projekt 6 als Verweis wiederverwenden, sowie die Übergänge Überblende und Stinger. Der Ablaufplan ist `automatisation/conducteur-emission.de.json` (für jede Sprache `conducteur-emission.<Sprache>.json`).

**Spuren:**

| Quelle | Spuren | Stummgeschaltet |
|---|---|---|
| Moderatorin (Greenscreen) | 1 und 2 | nein |
| Gast (Video) | 1 und 3 | nein |
| Musik | 1 und 4 | nein |

In unserem ersten Test waren die per WebSocket eingestellten Spuren nicht in der Datei der Sammlung gespeichert worden, weil OBS sie nicht erneut gespeichert hatte: Das ist die Ursache seines Scheiterns (siehe unten). Prüfen Sie die Spuren in den erweiterten Audioeigenschaften noch einmal, bevor Sie die Sendung ablaufen lassen.

**Test des Autors (T-PRJ10, zweiter Durchgang, bestanden)**: Ablauf durch `prj10_conducteur.py --diffuser`; Aufnahme mit Apple H.264 (Hardware) bei 8.000 kbit/s, Livestream an den lokalen Server mit 4.000 kbit/s.

```
OK   A1 vidéo lisible              h264 1920x1080  (+1 pt)
OK   A2 définition 1920x1080       1920x1080  (+1 pt)
OK   A3 images par seconde ≈ 30    30.00
OK   A4 durée de 8 à 10 min        8.33 min  (+1 pt)
OK   B1 quatre pistes audio        4 piste(s)  (+1 pt)
OK   B2 chaque piste audible       1: -15 dB ; 2: -17 dB ; 3: -16 dB ; 4: -31 dB  (+1 pt)
OK   B3 pistes 2, 3, 4 distinctes  2-3: 0.11 ; 2-4: -0.98 ; 3-4: -0.12  (+1 pt)
OK   C1 déroulé dans l'ordre       Générique → Présentation → Démonstration → Invité → Conclusion → Fin de l'émission  (+1 pt)
OK   C2 images perdues < 0,5 %     0.00 %  (+1 pt)
Points automatiques : 8 sur 8
RÉUSSI
```

(Tatsächliche Ausgabe des Skripts, auf Französisch, mit der französischen Sammlung. Die Kriterien: A1 Video lesbar, A2 Auflösung, A3 Bilder pro Sekunde, A4 Dauer von 8 bis 10 min, B1 vier Audiospuren, B2 jede Spur hörbar, B3 Spuren 2, 3, 4 verschieden, C1 Ablauf in der richtigen Reihenfolge, C2 verlorene Bilder < 0,5 %; „Points automatiques : 8 sur 8“ = automatische Punkte: 8 von 8. In der deutschen Sammlung heißen die Szenen Vorspann, Vorstellung, Vorführung, Gast, Abschluss, Ende der Sendung.)

Der Ablaufplan hat die geplanten Zeiten auf 0,1 s genau eingehalten: letzte Szene bei 480,1 s statt 480 s, Ende bei 500,1 s. Keines der 15.008 Bilder ging verloren. Der Livestream, 420 s lang von `verifier_direct.py` verfolgt, ergab 29,99 Bilder pro Sekunde, 4.000 kbit/s und höchstens alle 2 s einen Keyframe, mit einem AAC-Ton bei −20,1 dB: RÉUSSI.

**Erster Test, gescheitert (Log des Autors, nicht mitgeliefert)**: B3 „NON“ (nein). Die Spuren 2, 3 und 4 waren identisch (Korrelationen von 1,00), und die Moderatorin war stummgeschaltet. Die Spuren waren per WebSocket eingestellt worden, aber die Sammlung war nicht gespeichert worden. Das Kapitel erwähnt diesen Test im Kasten „Das sollten Sie sehen“ in Abschnitt 16.5.

**Die 12 manuellen Punkte** werden beim Anhören und Ansehen vergeben, mit der Prüfliste aus dem Kapitel in der Hand (Titel lesbar, Keying ohne Saum, Bauchbinde des Gastes verdeckt nicht das Gesicht, Stimmen verständlich, Musik unter den Stimmen, Ende ohne Abbruch …). Sie wurden für diese Lösung nicht vergeben: Für das Buch wurde nichts mit dem Kopfhörer abgehört, und diese Punkte hängen vom Urteil der Person ab, die zuhört.

Angestrebte Gesamtpunktzahl vor dem ersten öffentlichen Livestream: mindestens 16 von 20, darunter die 8 automatischen Punkte.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| B3 „NEIN“ (französische Ausgabe: „NON“), Korrelationen 1,00 | Quellen auf allen Spuren geblieben | Tabelle der Spuren, dann die Sammlung speichern |
| Spur 2 stumm | Moderatorin stummgeschaltet | Heben Sie die Stummschaltung im Audiomixer auf |
| C1: Eine Szene fehlt | Szene nach dem Schreiben des Ablaufplans umbenannt | Korrigieren Sie den Ablaufplan oder die Sammlung |
| A4: 7 min 59 s | Aufnahme nach dem Vorspann gestartet | Starten Sie die Aufnahme vor der ersten Szene |
