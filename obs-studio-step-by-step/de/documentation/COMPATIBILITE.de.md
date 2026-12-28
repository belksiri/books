# Kompatibilität der Ressourcen

Stand: 26.12.2026. Alle echten Tests wurden auf **einem einzigen System** durchgeführt: macOS 26 auf einem Mac mit Apple-Chip (M1 Pro), mit OBS Studio 33.0.3 und obs-websocket 5.7.6, ausgehend von einer frischen Kopie des Begleitmaterials (Archiv in einen leeren Ordner entpackt).

Legende:

- **Ausprobiert**: echter Test auf dem genannten System;
- **Kontrolliert**: automatische Kontrolle der Dateien oder Lektüre des Codes von OBS 33.0.3, ohne Bedienung in OBS;
- **Laut Dokumentation**: Angabe aus der offiziellen Dokumentation und dem Quellcode von OBS.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS. Melden Sie jede Abweichung (siehe `mises-a-jour/`).

## Installation und Import

| Ressource | macOS | Windows | Linux |
|---|---|---|---|
| Archiv und Prüfsummen (`shasum -a 256 -c SHA256SUMS.txt`) | Ausprobiert: alle Prüfsummen korrekt | Laut Dokumentation (`certutil -hashfile`) | Laut Dokumentation |
| `scripts/installer_ressources.py`, 5 Sprachen | Ausprobiert: 12 Sammlungen und 9 Profile pro Sprache vorbereitet; ohne `--enregistrements` wird kein Ordner geschrieben | Laut Dokumentation | Laut Dokumentation |
| Methode A – vom Skript vorbereitete Sammlungen, dann **Szenensammlung › Importieren...** | Ausprobiert: die 60 Sammlungen (12 × 5 Sprachen) von OBS geladen, alle Namen verschieden, Szenen, Quellen, Texte und Übergänge wie erwartet | Laut Dokumentation | Laut Dokumentation |
| Methode B – Ordner eines Projekts, ohne Python | Kontrolliert: Regel des Importers von OBS 33.0.3 auf die 10 Projektarchive angewandt, alle Pfade `./medias/…` aufgelöst | Laut Dokumentation | Laut Dokumentation |
| Methode C – **Auf fehlende Dateien prüfen** › **Ordner durchsuchen …** | Kontrolliert (Code von OBS 33.0.3: Suche anhand des Dateinamens) | Laut Dokumentation | Laut Dokumentation |

## Profile

| Profil | macOS | Windows | Linux |
|---|---|---|---|
| Tutorial 1080p30, Bewegung 1080p60, Getrennte Spuren, Sendung 4 Spuren, Lokaler Livestream – **x264** | Ausprobiert: Aufnahme (oder lokaler Livestream) für jedes erfolgreich, kein Bild verloren | Laut Dokumentation: x264 gibt es auf allen drei Systemen | Laut Dokumentation |
| Tutorial 1080p30, Bewegung 1080p60, Sendung 4 Spuren, Lokaler Livestream – **Apple** | Ausprobiert, gleiches Ergebnis | Entfällt (nur macOS) | Entfällt |

Messungen auf einem einzigen Mac: Das sind Ausgangspunkte. Beginnen Sie auf einem anderen Computer mit einem Test von 30 s (Kapitel 8, „Videoeinstellungen und hochwertige Aufnahmen“).

## Werkzeuge

| Ressource | macOS | Windows | Linux |
|---|---|---|---|
| `verifier_enregistrement.py`, `verifier_pistes.py` | Ausprobiert (bestandene und abgelehnte Fälle) | Laut Dokumentation | Laut Dokumentation |
| `comparer_images.py` (Projekt 4) | Ausprobiert | Laut Dokumentation | Laut Dokumentation |
| `serveur/mediamtx-livre.yml` (MediaMTX 1.23.0, nicht mitgeliefert) | Ausprobiert: lauscht nur auf dem Rechner selbst (127.0.0.1:1935), fiktiver Schlüssel akzeptiert, anderer Schlüssel abgelehnt | Laut Dokumentation | Laut Dokumentation |
| `verifier_direct.py`, `horloge.py` | Ausprobiert (Livestreams von 15 bis 280 s; abgelehnter Fall: kein Livestream) | Laut Dokumentation | Laut Dokumentation |
| Virtuelle Kamera (Projekt 6) | Ausprobiert, mit OBS selbst als Client; keine Videokonferenz-Anwendung geöffnet | Laut Dokumentation | Laut Dokumentation (v4l2loopback) |
| `automatisation/` (Beispiele, `commun.py`, `obsclient.py`) | Ausprobiert mit Python 3.12 und `websockets`; Fehlerfälle ausprobiert (Passwort fehlt oder falsch, OBS geschlossen, Server deaktiviert, unbekannte Szene) | Laut Dokumentation (`.venv\Scripts\activate`, `$env:` unter PowerShell) | Laut Dokumentation |
| Projekt 9 (`prj09_enregistrement.py` und seine Tests) | Ausprobiert in den 5 Sprachen | Laut Dokumentation | Laut Dokumentation |
| Projekt 10 (`prj10_conducteur.py`, `verifier_emission.py`) | Ausprobiert; die 12 Punkte der Prüfliste zum Hören und Sehen muss ein Mensch beurteilen | Laut Dokumentation | Laut Dokumentation |
| Integrierte Skripte `journal_scenes.lua` und `.py` | Ausprobiert (Lua; Python 3.11 im Format „framework“) | Laut Dokumentation (64-Bit-Python erforderlich) | Laut Dokumentation |
| `lire_journal.py`, `verifier_collection.py` | Ausprobiert | Laut Dokumentation (Speicherorte unter Windows im Code vorgesehen) | Laut Dokumentation |
| `generer_medias_*.py` (optional, Pillow) | Ausprobiert; das Video zu Kapitel 8 wird nicht bytegenau reproduziert (zufälliger Hintergrund), daher wird es mitgeliefert | Laut Dokumentation | Laut Dokumentation |

## Systemspezifische Quellen

Die Sammlungen enthalten macOS-spezifische Quellen: **macOS-Bildschirmaufnahme** und die Quelle für Videoaufnahmegeräte. Unter Windows oder Linux meldet OBS sie als nicht verfügbar; ersetzen Sie sie durch die Bildschirm- oder Fensteraufnahme und die Kameraquelle Ihres Systems (Kapitel 3 und 13).

## Schrift

Die Texte der Sammlungen verwenden **DejaVu Sans** (Book und Bold). Sie wird in `polices/` mitgeliefert (Version 2.34): Installieren Sie sie, bevor Sie eine Sammlung importieren (siehe `LIESMICH.md`). Ausprobiert unter macOS: Schrift von OBS erkannt, kein Text außerhalb des Bildes. Unter Linux ist sie oft schon installiert.
