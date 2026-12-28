# Projekt 3: eine kommentierte Vorführung von drei Minuten

Kapitel 11 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-03.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch11-projet-03-tutoriel.json` (in OBS: „Schritt für Schritt — Tutorial“).
- **Profil**: `profils/de/PAP_Tutoriel_1080p30_x264` – Software-Vorführung, Diashow, ruhige Bildschirmaufnahme (Windows, macOS, Linux).
- **Profil**: `profils/de/PAP_Tutoriel_1080p30_Apple` – Gleiche Verwendung mit dem Hardware-Encoder des Mac: schont den Prozessor (macOS).
- **Medien**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH04/logo-fictif.png`, `medias/CH05/intervenant-30s.mp4`, `medias/CH11/application-demo.html`, `medias/CH11/commentaire-3min.wav` (gemeinsames Medienarchiv).
- **Werkzeug**: `scripts/application_demonstration.py`.
- **Werkzeug**: `scripts/verifier_publication.py`.
- **Werkzeug**: `fiches/liste-controle-publication.de.md`.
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
- Nach dem Import: Starten Sie zuerst den Rechner (python3 scripts/application_demonstration.py) und wählen Sie dann sein Fenster in „Aufnahme der Anwendung“.

## Prüfen

`python3 scripts/verifier_publication.py MON-FICHIER.mp4 --duree 150 210 --chapitres-min 5 --langue de`

## Lösung

`corriges/CH11/corriges-CH11.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden für die Aufnahme und das erneute Laden der Sammlung.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
