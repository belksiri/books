# Kapitel 10 – Lösungen

Lösungen der Übungen 10.1 und 10.2 („Übergänge, Studio-Modus und Regie“). Lizenz CC BY 4.0. Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Übung 10.1 – Eine Sequenz per Tastatur steuern

**Erwartete Hotkeys:** in Einstellungen › Hotkeys, Filter „Zur Szene wechseln“: Einstellung 1 = ⌥1, Einstellung 2 = ⌥2, … Einstellung 5 = ⌥5. Auf einer französischen AZERTY-Tastatur zeigt OBS ⌥&, ⌥É, ⌥", ⌥', ⌥( an: Das ist normal.

**Messung des Autors** (`verifier_sequence.py FICHIER --ordre 1 3 2 5 4`):

```
plan 1      0.0 s →    4.1 s   (4.2 s)
plan 3      4.5 s →    8.2 s   (3.8 s)
plan 2      8.6 s →   12.4 s   (3.9 s)
plan 5     12.7 s →   16.5 s   (3.9 s)
plan 4     16.8 s →   20.8 s   (4.1 s)
Ordre vu      : 1 3 2 5 4
Ordre imposé  : 1 3 2 5 4
RÉUSSI
```

(Tatsächliche Ausgabe des Skripts, auf Französisch: „plan“ = Einstellung, „Ordre vu“ = erkannte Reihenfolge, „Ordre imposé“ = vorgegebene Reihenfolge, „RÉUSSI“ = bestanden. Mit `--langue de` zeigt das Skript „Erkannte Reihenfolge“, „Vorgegebene Reihenfolge“ und „BESTANDEN“.)

Die 0,3 bis 0,4 s zwischen zwei Einstellungen sind die Überblende von 300 ms.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Eine Taste bewirkt nichts (Mac) | OBS war nicht die aktive Anwendung | Klicken Sie vor dem Start in OBS; oder erteilen Sie die Berechtigung zur Eingabeüberwachung |
| „Plans trop courts“ (Einstellungen zu kurz) | Zwei Tastendrücke zu dicht hintereinander | Zählen Sie zwischen zwei Tastendrücken bis vier |
| Erkannte Reihenfolge weicht ab | Falsche Taste oder Hotkey der falschen Szene zugewiesen | Lesen Sie die Seite Hotkeys noch einmal |
| Die erste erkannte Einstellung ist nicht 1 | Aufnahme in einer anderen Szene gestartet | Klicken Sie vor dem Start auf „Einstellung 1“ |

---

## Übung 10.2 – In der Multiview vorbereiten

Vor dem Klick auf „Übergang“: Vorschau (oben links) = Einstellung 4; Programm (oben rechts) = die bisherige Szene, deren Miniatur rot umrandet ist. Danach: Programm = Einstellung 4, Miniatur von Einstellung 4 rot umrandet; die Vorschau übernimmt die bisherige Szene (Tausch). Wenn der Klick auf die Miniatur das Programm direkt ändert, war der Studio-Modus nicht aktiviert.
