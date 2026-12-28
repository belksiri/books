# Kapitel 11 – Lösungen

Lösungen der Übung 11.1 und des Projekts 3 („Tutorials und Software-Demos“). Lizenz CC BY 4.0. Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Es wurde nichts online veröffentlicht.

---

## Projekt 3 – Eine kommentierte Vorführung von drei Minuten

**Lösung:** die Sammlung `collections/de/ch11-projet-03-tutoriel.json` (sechs Szenen), mit Ihrem in „Aufnahme der Anwendung“ gewählten Fenster.

**Messung des Autors** (`verifier_publication.py FICHIER --duree 150 210 --chapitres-min 5`):

```
OK   Conteneur                    .mp4
OK   Vidéo                        h264 1920×1080
OK   Images par seconde           30.00
OK   Audio                        aac 2 can.
OK   Durée                        189.7 s
OK   Images noires > 0.5 s        0
OK   Silences > 5.0 s             0
OK   Marqueurs posés              5
       16.1 s  Sans nom 1
       51.1 s  Sans nom 2
       91.1 s  Sans nom 3
      131.1 s  Sans nom 4
      176.1 s  Sans nom 5
RÉUSSI
```

(Tatsächliche Ausgabe des Skripts, auf Französisch, mit der französischen Oberfläche von OBS aufgenommen. Zeilen: Container, Video, Bilder pro Sekunde, Audio, Dauer, schwarze Bilder > 0,5 s, Stille > 5,0 s, gesetzte Markierungen; „NON“ bedeutet nicht bestanden. In der deutschen Oberfläche heißen die Markierungen „Unbenannt 1“, „Unbenannt 2“ usw.)

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| „Silences > 5.0 s“ am Ende | Nach dem Ende des Kommentars beendet | Beenden Sie während des letzten Satzes |
| „Dauer“ NEIN (französische Ausgabe: „Durée“ NON) | Abschnitte zu lang oder zu kurz | Folgen Sie dem Ablauf; proben Sie einmal |
| Weniger als 5 Markierungen | ⌥M gedrückt, während der Rechner im Vordergrund war, oder Format MKV | Klicken Sie vor ⌥M in OBS; hybrides MP4 |
| Schwarze Aufnahme | Fenster nicht gewählt | Eigenschaften von „Aufnahme der Anwendung“ |

---

## Übung 11.1 – Die Prüfung vor der Veröffentlichung

**Fehlerhafte Datei des Autors** (MKV, 5 s Schwarz, Kommentar abgeschnitten, 30 s):

```
NON  Conteneur                    .mkv
OK   Vidéo                        h264 1920×1080
OK   Images par seconde           30.00
OK   Audio                        aac 2 can.
NON  Durée                        30.6 s
NON  Images noires > 0.5 s        1 : 0.0–5.3 s
NON  Silences > 5.0 s             1 : 0.0 s
NON  Marqueurs posés              0
À REVOIR
```

**Ausgefüllte Prüfliste für das Projekt des Autors:** persönliche Daten: keine (nur das Fenster, fiktive Daten); Ton: Kommentar von Anfang bis Ende vorhanden, −17 LUFS; Lesbarkeit: Text ab 16 pt in 480p lesbar (Messung aus dem Kapitel); Anfang und Ende: Begrüßung von 16 s, Ende von 14 s, kein Schwarz; Kapitel: fünf, eines pro Abschnitt, auf der Plattform umzubenennen; Datei: RÉUSSI.
