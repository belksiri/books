# Projekt 6: ein virtuelles Studio ohne echten Greenscreen

Kapitel 13 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-06.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch13-projets-06-07-studio.json` (in OBS: „Schritt für Schritt — Studio“).
- **Medien**: `medias/CH05/diapo-1.png`, `medias/CH09/bandeau-nom.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH13/bureau-studio.png`, `medias/CH13/decor-studio.png` (gemeinsames Medienarchiv).
- **Schrift**: DejaVu Sans, wenn die Sammlung Texte enthält (siehe `demarrage/GUIDE-DEBUTANT.de.md`, Schritt 4).

## Loslegen

1. Entpacken Sie das gemeinsame Medienarchiv `obs-studio-pas-a-pas-medias-communs.zip` in den Ordner des Begleitmaterials: Es legt den Ordner `medias` an.
2. Bereiten Sie die Sammlungen für Ihren Computer vor: `python3 scripts/installer_ressources.py --langue de`;
   sie werden in `a-importer/collections/` geschrieben.
   Ohne Python: Importieren Sie die Datei aus `collections/de/` direkt und klicken Sie dann im Fenster „Fehlende Dateien“
   auf „Ordner durchsuchen …“ und wählen Sie den Ordner `medias` (Methode C der Einstiegsanleitung).
3. In OBS: **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen“, Datei wählen, dann „Importieren“.
   Öffnen Sie die Sammlung anschließend im Menü **Szenensammlung**.
- Nach dem Import: Für Projekt 7: Starten Sie die virtuelle Kamera und wählen Sie dann „OBS Virtual Camera“ in der Quelle „Rückkanal“.

## Prüfen

Vergleichen Sie Ihre beiden Einstellungen mit Abbildung 13.6 im Buch; öffnen Sie zum Vergleich die mitgelieferte Sammlung.

## Lösung

`corriges/CH13/corriges-CH13.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden mit dem Video des Begleitmaterials; die Variante mit einer Webcam vor einem Greenscreen ist laut Dokumentation beschrieben.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
