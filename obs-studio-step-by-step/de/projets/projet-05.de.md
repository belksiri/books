# Projekt 5: Stimme und Musik auf getrennten Spuren

Kapitel 8 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-05.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch08-reglages-video.json` (in OBS: „Schritt für Schritt — Videoeinstellungen“).
- **Profil**: `profils/de/PAP_Pistes_separees_x264` – Projekt 5: Mischung, Stimme und Musik auf drei Spuren (Windows, macOS, Linux).
- **Medien**: `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH08/musique-demo-30s.wav`, `medias/CH08/voix-demo-30s.wav` (gemeinsames Medienarchiv).
- **Werkzeug**: `scripts/verifier_pistes.py`.
- **Werkzeug**: `scripts/verifier_enregistrement.py`.
- **Schrift**: DejaVu Sans, wenn die Sammlung Texte enthält (siehe `demarrage/GUIDE-DEBUTANT.de.md`, Schritt 4).

## Loslegen

1. Entpacken Sie das gemeinsame Medienarchiv `obs-studio-pas-a-pas-medias-communs.zip` in den Ordner des Begleitmaterials: Es legt den Ordner `medias` an.
2. Bereiten Sie die Sammlungen für Ihren Computer vor: `python3 scripts/installer_ressources.py --langue de`;
   sie werden in `a-importer/collections/` geschrieben.
   Ohne Python: Importieren Sie die Datei aus `collections/de/` direkt und klicken Sie dann im Fenster „Fehlende Dateien“
   auf „Ordner durchsuchen …“ und wählen Sie den Ordner `medias` (Methode C der Einstiegsanleitung).
3. In OBS: **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen“, Datei wählen, dann „Importieren“.
   Öffnen Sie die Sammlung anschließend im Menü **Szenensammlung**.
4. **Profil › Importieren...**: Wählen Sie den Ordner des gewünschten Profils in `profils/de/` (unter Windows und Linux das x264-Profil).

## Prüfen

`python3 scripts/verifier_pistes.py MON-FICHIER.mkv --langue de`

## Lösung

`corriges/CH08/corriges-CH08.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden. Variante mit Mikrofon: bei der Vorbereitung des Buchs ausprobiert.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
