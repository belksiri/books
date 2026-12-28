# Projekt 2: eine Präsentation in vier Szenen

Kapitel 4 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-02.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch04-projet-02-construire.json` (in OBS: „Schritt für Schritt — Aufbauen“).
- **Medien**: `medias/CH03/demonstration.html`, `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH04/image-cible-grille.fr.png`, `medias/CH04/image-cible.fr.json`, `medias/CH04/image-cible.fr.png`, `medias/CH04/logo-fictif.png`, `medias/CH05/intervenant-30s.mp4` (gemeinsames Medienarchiv).
- **Schrift**: DejaVu Sans, wenn die Sammlung Texte enthält (siehe `demarrage/GUIDE-DEBUTANT.de.md`, Schritt 4).

## Loslegen

1. Entpacken Sie das gemeinsame Medienarchiv `obs-studio-pas-a-pas-medias-communs.zip` in den Ordner des Begleitmaterials: Es legt den Ordner `medias` an.
2. Bereiten Sie die Sammlungen für Ihren Computer vor: `python3 scripts/installer_ressources.py --langue de`;
   sie werden in `a-importer/collections/` geschrieben.
   Ohne Python: Importieren Sie die Datei aus `collections/de/` direkt und klicken Sie dann im Fenster „Fehlende Dateien“
   auf „Ordner durchsuchen …“ und wählen Sie den Ordner `medias` (Methode C der Einstiegsanleitung).
3. In OBS: **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen“, Datei wählen, dann „Importieren“.
   Öffnen Sie die Sammlung anschließend im Menü **Szenensammlung**.
- Nach dem Import: Wählen Sie in „Demo-Aufnahme“ das Fenster der Vorführseite.

## Prüfen

Vergleichen Sie Ihre vier Szenen mit Abbildung 4.11 im Buch; öffnen Sie zum Vergleich die mitgelieferte Sammlung.

## Lösung

`corriges/CH04/corriges-CH04.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
