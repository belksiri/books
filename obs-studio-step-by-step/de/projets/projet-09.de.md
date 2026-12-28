# Projekt 9: eine automatisierte Aufnahme mit Bericht

Kapitel 14 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-09.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch14-projet-09-automatiser.json` (in OBS: „Schritt für Schritt — Automatisieren“).
- **Medien**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH08/demo-ch08-1080p60-20s.mp4` (gemeinsames Medienarchiv).
- **Werkzeug**: `automatisation/`.
- **Schrift**: DejaVu Sans, wenn die Sammlung Texte enthält (siehe `demarrage/GUIDE-DEBUTANT.de.md`, Schritt 4).

## Loslegen

1. Entpacken Sie das gemeinsame Medienarchiv `obs-studio-pas-a-pas-medias-communs.zip` in den Ordner des Begleitmaterials: Es legt den Ordner `medias` an.
2. Bereiten Sie die Sammlungen für Ihren Computer vor: `python3 scripts/installer_ressources.py --langue de`;
   sie werden in `a-importer/collections/` geschrieben.
   Ohne Python: Importieren Sie die Datei aus `collections/de/` direkt und klicken Sie dann im Fenster „Fehlende Dateien“
   auf „Ordner durchsuchen …“ und wählen Sie den Ordner `medias` (Methode C der Einstiegsanleitung).
3. In OBS: **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen“, Datei wählen, dann „Importieren“.
   Öffnen Sie die Sammlung anschließend im Menü **Szenensammlung**.

## Prüfen

`cd automatisation/de && PRJ09_CONDUCTEUR=../conducteur.de.json python -m pytest ../tests -v   (OBS geöffnet, WebSocket-Server aktiv)`

## Lösung

`corriges/CH14/corriges-CH14.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden, in allen fünf Sprachen.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
