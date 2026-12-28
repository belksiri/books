# Kapitel 1 – Lösung

Lösung der Übung 1.1 aus Kapitel 1 („Was OBS Studio leistet und wie es funktioniert“). Lizenz CC BY 4.0.

---

## Übung 1.1 – Für jeden Zweck die passende Ausgabe

| Situation | Ausgabe | Weg des Tons |
|---|---|---|
| (a) Tutorial, das nächste Woche veröffentlicht werden soll | **Aufnahme** | Mikrofon (oder mitgelieferte Stimme) → Audiomixer von OBS → Kodierung → Datei |
| (b) Teambesprechung mit dem Logo des Vereins | **Virtuelle Kamera** | Die virtuelle Kamera überträgt nur das Bild. Ihre Stimme geht direkt vom Mikrofon in die Konferenzsoftware, in der Sie Ihr gewohntes Mikrofon einstellen |
| (c) Live-Kurs, von dem Sie eine Kopie behalten | **Livestream und Aufnahme**, gleichzeitig | Mikrofon → Mixer → Kodierung → Streaming-Plattform **und** Datei |
| (d) Vorführung, die an einen Kunden geschickt wird | **Aufnahme** | Wie (a); eine Datei lässt sich per Nachricht oder über einen Freigabelink weitergeben |

**Erwartete Begründungen:**

- **(a)** und **(d)**: Nichts ist live. Eine Datei lässt sich vor dem Versand prüfen, neu aufnehmen oder schneiden.
- **(b)**: Die Konferenzsoftware erwartet eine Kamera. OBS stellt ihr eine bereit, die die zusammengestellte Szene zeigt (Sie und das Logo). Der häufige Fehler besteht darin, den Ton von OBS in der Besprechung zu suchen: Er ist dort nicht.
- **(c)**: Die Ausgaben laufen gleichzeitig. Der Livestream dient den Teilnehmenden, die Datei der späteren Wiedergabe.

**Erfolgskriterium:** vier zutreffende Antworten, jede begründet; bei (b) läuft der Ton über die Konferenzsoftware, nicht über OBS.
