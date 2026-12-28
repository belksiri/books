# Projekt 4: ein Lehrvideo gestalten

Kapitel 9 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-04.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch09-projet-04-composer.json` (in OBS: „Schritt für Schritt — Komponieren“).
- **Medien**: `medias/CH09/bandeau-nom.png`, `medias/CH09/cadre-rond.png`, `medias/CH09/fond-cours.png`, `medias/CH09/image-cible-prj04.fr.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH09/intervenant-terne-30s.mp4`, `medias/CH09/lut-chaude.cube`, `medias/CH09/masque-rond.png` (gemeinsames Medienarchiv).
- **Werkzeug**: `scripts/comparer_images.py`.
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

`python3 scripts/comparer_images.py MON-IMAGE.png medias/CH09/image-cible-prj04.fr.png --langue de`

## Lösung

`corriges/CH09/corriges-CH09.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden; das Bild wurde mit der Screenshot-Funktion der Ausgabe aufgenommen, die dem Menü „Screenshot (Vorschau)“ entspricht.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
