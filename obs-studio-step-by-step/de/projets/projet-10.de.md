# Projekt 10: eine vollständige Sendung produzieren

Kapitel 16 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-10.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch16-projet-10-emission.json` (in OBS: „Schritt für Schritt — Sendung“).
- **Profil**: `profils/de/PAP_Emission_4pistes_Apple` – Projekt 10: Sendung auf vier Spuren aufgenommen (Mischung, Moderatorin, Gast, Musik) (macOS).
- **Profil**: `profils/de/PAP_Emission_4pistes_x264` – Projekt 10 ohne Hardware-Encoder (Windows, macOS, Linux).
- **Profil**: `profils/de/PAP_Direct_local_Apple` – Projekt 8: Probe eines Livestreams zum lokalen Server des Buchs, 4.000 kbit/s, Ausgabemodus Einfach (macOS).
- **Profil**: `profils/de/PAP_Direct_local_x264` – Gleiche Probe ohne Hardware-Encoder; Ausgabemodus Erweitert, um alle 2 s einen Keyframe festzulegen (Windows, macOS, Linux).
- **Medien**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH05/diapo-1.png`, `medias/CH07/musique-fond-30s.wav`, `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH09/bandeau-nom.png`, `medias/CH09/intervenant-fond-vert-30s.mp4`, `medias/CH10/stinger-1s.webm`, `medias/CH13/bureau-studio.png`, `medias/CH13/decor-studio.png`, `medias/CH16/invite-60s.mp4` (gemeinsames Medienarchiv).
- **Werkzeug**: `scripts/verifier_emission.py`.
- **Werkzeug**: `automatisation/de/prj10_conducteur.py`.
- **Werkzeug**: `automatisation/conducteur-emission.de.json`.
- **Werkzeug**: `serveur/mediamtx-livre.yml`.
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

`python3 scripts/verifier_emission.py MON-EMISSION.mov --deroule deroule.json --langue de`

## Lösung

`corriges/CH16/corriges-CH16.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden mit der französischen Sammlung; Sammlungen der anderen Sprachen in OBS geladen. Stream nur zum lokalen Server. Die 12 Punkte der Prüfliste zum Hören und Sehen beurteilen Sie selbst.

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
