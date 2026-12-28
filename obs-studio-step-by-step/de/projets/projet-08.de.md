# Projekt 8: lokale Generalprobe eines Livestreams

Kapitel 12 des Buchs „OBS Studio — Schritt für Schritt“. Kennung: PRJ-08.

## Was Sie brauchen

- **Sammlung**: `collections/de/ch12-projet-08-diffuser.json` (in OBS: „Schritt für Schritt — Senden“).
- **Profil**: `profils/de/PAP_Direct_local_Apple` – Projekt 8: Probe eines Livestreams zum lokalen Server des Buchs, 4.000 kbit/s, Ausgabemodus Einfach (macOS).
- **Profil**: `profils/de/PAP_Direct_local_x264` – Gleiche Probe ohne Hardware-Encoder; Ausgabemodus Erweitert, um alle 2 s einen Keyframe festzulegen (Windows, macOS, Linux).
- **Medien**: `medias/CH04/fond-accueil.png`, `medias/CH04/fond-fin.png`, `medias/CH08/demo-ch08-1080p60-20s.mp4`, `medias/CH08/musique-demo-30s.wav` (gemeinsames Medienarchiv).
- **Werkzeug**: `serveur/mediamtx-livre.yml`.
- **Werkzeug**: `scripts/horloge.py`.
- **Werkzeug**: `scripts/verifier_direct.py`.
- **Werkzeug**: `fiches/fiche-repetition-direct.de.md`.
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
- Nach dem Import: Starten Sie die Uhr (python3 scripts/horloge.py) und wählen Sie dann ihr Fenster in „Uhr“.
- Nach dem Import: Richten Sie den Streamingdienst selbst ein (Kapitel 12) oder importieren Sie das Profil „Lokaler Livestream“: Eine Sammlung enthält nie einen Schlüssel.

## Prüfen

`python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --debit 3400 4600 --langue de`

## Lösung

`corriges/CH12/corriges-CH12.de.md` (Lizenz CC BY 4.0). Die mitgelieferte Sammlung ist ebenfalls eine Lösung: Vergleichen Sie sie mit Ihrer.

## Test

Unter macOS ausprobiert: bestanden, zum lokalen Server des Buchs (kein Livestream zu einer Plattform).

Die praktischen Prüfungen wurden unter macOS mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.
