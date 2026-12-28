# Kapitel 3 – Lösungen

Lösungen der Übungen 3.1 bis 3.3 und des Projekts aus Kapitel 3 („Die erste Aufnahme in zwanzig Minuten“). Lizenz CC BY 4.0.

Die genannten Zahlen wurden auf dem Computer des Autors gemessen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. **Ihre Zahlen werden abweichen** (Dateigröße, Encoder): Das ist normal.

---

## Projekt 1 – Ihre erste aufgenommene Vorführung

**Ergebnis des Autors:** `.mov`-Datei von 59,9 s; 1920 × 1080, 30 Bilder pro Sekunde, H.264; eine Audiospur; 2,3 MB.

**Prüfung ohne Python:** Öffnen Sie die Datei in QuickTime Player und dann **Fenster › Filminformationen einblenden**: Dauer nahe 1 min, eine Videospur, eine Audiospur. Hören Sie hin: Die Demostimme ist vorhanden.

**Prüfung mit Python:**

```bash
python3 verifier_enregistrement.py VOTRE-FICHIER.mov --duree-min 55 --langue de
```

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Schwarzes Bild | Berechtigung zur Bildschirmaufnahme fehlt (Mac) | Kapitel 2, dann OBS neu starten |
| Datei stumm | Stimme nicht gestartet oder Quelle stummgeschaltet | Pegelanzeige der Stimme während der Aufnahme |
| Ton doppelt | Bildschirmaufnahme nicht stummgeschaltet | Lautsprechersymbol der Bildschirmaufnahme im Audiomixer |
| Dauer deutlich kürzer | Zu früh beendet oder Pause vergessen | Behalten Sie die Dauer in der Statusleiste im Blick |

---

## Übung 3.1 – Dreißig geprüfte Sekunden

**Kriterium:** Die Datei dauert 30 s, auf eine Sekunde genau, **ohne die Pause**: Während der Pause wird nichts aufgenommen. Im Test des Autors ergaben 6 s Aufnahme, etwa 23 s Pause und weitere 6 s eine Datei von 12,0 s.

```bash
python3 verifier_enregistrement.py VOTRE-FICHIER.mov --duree-min 29 --langue de
```

Dauert die Datei deutlich länger als 31 s, haben Sie die Pause wahrscheinlich in die 30 Sekunden eingerechnet. Zeigen die Filminformationen weniger als 29 s an, haben Sie zu früh beendet.

---

## Übung 3.2 – Das verschwundene Dock

**Die beiden Wege:**

1. Menü **Docks**, dann klicken Sie auf **Audiomixer**: Das Häkchen erscheint wieder, das Dock auch.
2. Menü **Docks › Docks zurücksetzen**: Die gesamte ursprüngliche Anordnung kehrt zurück, einschließlich des Mixers. Eine Bestätigung wird nicht verlangt.

**Sperren:** Sobald **Docks sperren** angehakt ist, lässt sich ein Dock über seine Titelleiste weder verschieben noch abtrennen. Das Zurücksetzen hebt die Sperre nicht auf: Entfernen Sie das Häkchen selbst, um Ihre Arbeitsfläche neu anzuordnen.

**Erfolgskriterium:** Sie können die beiden Wege nennen, und kein Dock bewegt sich mehr, sobald es gesperrt ist.

---

## Übung 3.3 – Die Bereiche benennen

| Buchstabe | Bereich | Etwas, das Sie dort tun |
|---|---|---|
| A | Quellen | Eine Aufnahme mit **+** hinzufügen; eine Quelle mit dem Auge ausblenden |
| B | Steuerung | Die Aufnahme starten und beenden; die Einstellungen öffnen |
| C | Vorschau | Das Bild prüfen; die Größe einer Quelle anpassen |
| D | Szenenübergänge | Den Effekt für den Wechsel zwischen zwei Szenen wählen |
| E | Statusleiste | Die Dauer der Aufnahme und die Prozessorauslastung ablesen |
| F | Szenen | Die aktive Szene wählen; eine hinzufügen |
| G | Audiomixer | Die Pegelanzeige ablesen; eine Quelle stummschalten; die Lautstärke einstellen |

Wenn Ihnen ein Bereich entgangen ist, lesen Sie den Rundgang in Kapitel 3 noch einmal („Das Hauptfenster verstehen: ein Rundgang“). Die Anordnung ist die einer frischen Installation: Wenn Sie Docks verschoben haben, kann Ihre abweichen (Menü **Docks › Docks zurücksetzen**).
