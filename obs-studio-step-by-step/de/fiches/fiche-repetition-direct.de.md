# Probenblatt für einen Livestream (Kapitel 12, Projekt 8)

Lizenz CC BY 4.0. Ein Blatt pro Probe. Proben Sie **lokal** (MediaMTX auf `127.0.0.1`) oder in einem privaten Livestream: nie vor Publikum.

Datum: ............ Computer: ............................ Verbindung: Kabel ☐ WLAN ☐

## 1. Bevor Sie live gehen

| ✓ | Punkt | Bemerkung |
|---|---|---|
| ☐ | Netzwerkkabel statt WLAN, wenn möglich | |
| ☐ | Backups, Synchronisationen und Downloads angehalten | |
| ☐ | Computer am Netzteil; weder Ruhezustand noch Bildschirmsperre während des Livestreams | |
| ☐ | Mitteilungen ausgeschaltet, private Fenster geschlossen | |
| ☐ | Warte- und Schlussszene bereit; Mikrofon geprüft | |
| ☐ | Statistiken geöffnet; Schlüssel nie auf dem Bildschirm | |

## 2. Einstellungen

| Einstellung | Gewählter Wert |
|---|---|
| Server (lokal: `rtmp://127.0.0.1:1935/livre`) | |
| Encoder, Videobitrate (kbit/s) | |
| Audiobitrate (kbit/s) | |
| Gemessene Upload-Bandbreite × 0,75 (kbit/s) | |
| Auflösung, Bilder pro Sekunde | |
| Keyframeintervall | 2 s |

Schreiben Sie den Streamschlüssel nie auf dieses Blatt.

## 3. Messungen während des Livestreams

| Messung | Wo Sie sie ablesen | Unser Test | Ihr Wert |
|---|---|---|---|
| Empfangene Bitrate (kbit/s) | `verifier_direct.py`, Zeile „débit vidéo réel“ (tatsächliche Videobitrate) | 4.001 | |
| Keyframes (s) | `verifier_direct.py`, „intervalle images clés“ (Keyframeintervall) | höchstens 1,97 | |
| Latenz (s) | Uhr in OBS und im Player, nebeneinander | 1,61 | |
| Ausgelassene Frames (Rendering) | Statistiken | 1 | |
| Übersprungene Frames (Kodierung) | Statistiken | 0 | |
| Ausgelassene Frames (Netzwerk) | Statistiken | 0 von 9.024 | |
| Urteil des Prüfskripts | `verifier_direct.py --langue de` | BESTANDEN | |

## 4. Unterbrechung und Wiederverbindung

| Frage | Unser Test | Ihre Beobachtung |
|---|---|---|
| Meldung der Statusleiste während der Unterbrechung | „Reconnexion…“ (französische Oberfläche; deutsch etwa „Verbindung getrennt. Verbindungsversuch … in … Sekunde(n)“) | |
| Zeit bis zur Wiederaufnahme nach dem Neustart des Servers | 0,3 s | |
| Empfängt der Zuschauer den Stream wieder? | ja, Prüfskript BESTANDEN | |
| Zeile im Log von OBS, die die Verbindung bestätigt | vorhanden | |

## 5. Bilanz

| ✓ | Punkt |
|---|---|
| ☐ | Start auf dem Warteschirm, Ende auf der Schlussszene |
| ☐ | Kein Frame verloren, oder Ursache gefunden (Netzwerk, Encoder, Rendering) |
| ☐ | Aufnahme lesbar, Bild und Ton |
| ☐ | Keine persönlichen Daten und kein Schlüssel auf dem Bildschirm |

Vor dem echten Livestream zu korrigieren: ...................................................................
