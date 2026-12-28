# Projekt 1: Ihre erste aufgenommene Vorführung

Kapitel 3 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-01.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch03-premier-enregistrement.json` (in OBS: „Schritt für Schritt — Erste Aufnahme“).
- **Profil**: `profils/de/PAP_Tutoriel_1080p30_x264` – Software-Vorführung, Diashow, ruhige Bildschirmaufnahme (Windows, macOS, Linux).
- **Profil**: `profils/de/PAP_Tutoriel_1080p30_Apple` – Gleiche Verwendung mit dem Hardware-Encoder des Mac: schont den Prozessor (macOS).
- **Medien**: `medias/CH03/demonstration.html`, `medias/CH03/voix-commentaire-60s.wav` (gemeinsames Medienarchiv).
- **Werkzeug**: `scripts/verifier_enregistrement.py`.
- **Werkzeug**: `scripts/fenetre_demonstration.py`.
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
- Nach dem Import: Wählen Sie in „macOS-Bildschirmaufnahme“ das Fenster der Vorführseite (medias/CH03/demonstration.html, in Ihrem Browser geöffnet).

## Prüfen

`python3 scripts/verifier_enregistrement.py MON-FICHIER.mov --resolution 1920x1080 --ips 30 --langue de`

## Lösung

`corriges/CH03/corriges-CH03.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden; HTML-Seite automatisch geprüft.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
