# Kapitel 7 – Lösung

Lösung der Übung 7.1 („Eine klare Stimme: Audiofilter“). Lizenz CC BY 4.0.

Die genannten Zahlen wurden auf dem Computer des Autors gemessen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, mit der verrauschten Stimme aus dem Begleitmaterial (eine synthetische Stimme, ohne Wörter).

---

## Übung 7.1 – Eine aufgenommene Stimme säubern

**Erwartete Kette, von oben nach unten:**

| Filter | Einstellungen |
|---|---|
| Rauschunterdrückung | Methode RNNoise |
| Rausch-Gate | Schließschwellwert −40 dB; Öffnungsschwellwert −30 dB; Zeiten auf Standard |
| 3-Band-Equalizer | Niedrig −6 dB |
| Kompressor | Verhältnis 4:1; Schwellwert −20 dB; Ausgabeverstärkung 4 dB |
| Limiter | Schwellwert −3 dB |

**Messungen des Autors** (`mesurer_niveaux.py`):

| Datei | Grundrauschen | Stimme | Abstand | Spitzenpegel |
|---|---|---|---|---|
| Ohne Filter | −39,2 dBFS | −9,1 dBFS | 30,1 dB | −0,9 dBFS |
| Mit der Kette | −78,0 dBFS | −14,3 dBFS | 63,7 dB | −5,8 dBFS |

Die Lautheit sinkt (von −12,6 auf −16,4 LUFS): Die Kette entfernt das Rauschen und verdichtet die Stimme. Erhöhen Sie die Ausgabeverstärkung des Kompressors, um die Lautstärke zurückzugewinnen; der Limiter schützt vor Spitzen.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Abstand kaum verbessert | Reihenfolge vertauscht (Kompressor vor der Unterdrückung) | Ordnen Sie: säubern, formen, schützen |
| Wortanfänge abgeschnitten | Schwellwerte des Gates zu hoch | Senken Sie den Öffnungsschwellwert |
| Spitzenpegel über −3 dBFS | Limiter fehlt oder steht nicht an letzter Stelle | Limiter ans Ende der Liste |
