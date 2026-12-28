# Begleitmaterial zum Buch „OBS Studio — Schritt für Schritt“

Ressourcen für die Übungen und die zehn Projekte des Buchs von LHAS BØTI (Édition Belksiri): Demomedien, Szenensammlungen, Profile, Prüfskripte und Lösungen. Dieses Buch ist weder mit dem Projekt OBS Studio verbunden noch von ihm genehmigt.

- **Referenzversion:** OBS Studio 33.0.3. Benachbarte Versionen funktionieren wahrscheinlich; gemeldete Unterschiede werden in `mises-a-jour/` verfolgt.
- **Systeme:** Die praktischen Prüfungen wurden unter macOS (Apple Silicon) mit OBS Studio 33.0.3 durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS (siehe `documentation/COMPATIBILITE.de.md`).
- **Zum ersten Mal hier?** Folgen Sie dem Leitfaden Schritt für Schritt: [`demarrage/GUIDE-DEBUTANT.de.md`](demarrage/GUIDE-DEBUTANT.de.md).

## Was dieser Ordner enthält

| Ordner | Inhalt |
|---|---|
| `demarrage/` | Einsteigerleitfaden: herunterladen, entpacken, installieren, importieren, prüfen |
| `collections/de/` | Die 12 Szenensammlungen der Übungen und Projekte, auf Deutsch (die anderen Sprachen stehen in den anderen Ausgaben des Begleitmaterials) |
| `profils/de/` | 9 Profile für Aufnahme und Livestream: Varianten x264 (alle Systeme) und Apple (nur Mac) |
| `medias/CHnn/` | Demomedien, nach Kapiteln geordnet: Videos, synthetische Stimmen, Musik, Bilder, Webseiten; jeder Ordner hat sein Manifest mit Prüfsummen. Sie kommen in einem eigenen, für alle Sprachen gemeinsamen Archiv, `obs-studio-pas-a-pas-medias-communs.zip`: Entpacken Sie es in diesen Ordner |
| `exercices/` | Tabelle der 26 Übungen: Erfolgskriterium, Ressourcen, Lösung, Testergebnis |
| `corriges/CHnn/` | Lösungen der Übungen und Projekte, Kapitel für Kapitel (`corriges-CHnn.de.md`); Lösungsskripte zu Kapitel 14 |
| `projets/` | Ein Blatt pro Projekt: Ressourcen, Einstieg, Prüfung, Lösung, Testergebnis |
| `scripts/` | Werkzeuge in Python 3, ohne zu installierende Bibliothek: Vorbereitung der Ressourcen, Prüfskripte, Tonmessung, Uhr, Rechner |
| `automatisation/` | Programme, die OBS über WebSocket steuern (Kapitel 14), Projekt 9 und seine Tests, Ablaufplan der Sendung (Kapitel 16); die deutschen Fassungen der Programme liegen in `automatisation/de/` |
| `scripts-obs/` | Integriertes Skript `journal_scenes`, in Lua und in Python (Kapitel 14); deutsche Fassung in `scripts-obs/de/` |
| `serveur/` | Einstellungen des lokalen Streaming-Servers aus Kapitel 12 und seine Anleitung (auf Französisch) |
| `fiches/` | Blätter zum Ausdrucken: Installationsbogen, Prüfliste vor der Veröffentlichung, Probe eines Livestreams, Kurzreferenz des Buchs |
| `mises-a-jour/` | Was sich mit neuen Versionen von OBS ändert, und die Errata des Buchs |
| `documentation/` | Aufbau des Begleitmaterials, Kompatibilität, Profile, Medienverzeichnis, Manifest aller Dateien |
| `modeles/`, `chaines/` | Quellen der Sammlungen und Profile (zum Neuerzeugen; zum Durcharbeiten des Buchs nicht nötig) |
| `LICENSES/` | Vollständige Texte der Lizenzen MIT, CC0 1.0 und CC BY 4.0 |

## Voraussetzungen

- **OBS Studio 33.0.3**.
- **Die Schrift DejaVu Sans**, bevor Sie eine Sammlung importieren (siehe unten).
- **Python 3.9 oder neuer**, ohne zusätzliche Bibliothek, für `scripts/` (nur die optionalen Mediengeneratoren brauchen Pillow). Zum Importieren der Sammlungen ist Python **optional** (Methoden B und C im Leitfaden).
- **FFmpeg** (`ffmpeg` und `ffprobe`) für die Prüfskripte der Aufnahmen und die Tonmessung.
- Nur für `automatisation/` (Kapitel 14 und 16): Python 3.11 oder neuer und die Bibliothek `websockets` (Lizenz BSD-3-Clause; ausprobiert in Version 17.4), installiert in einer virtuellen Umgebung.

## Schnellstart

Entpacken Sie zuerst das gemeinsame Medienarchiv `obs-studio-pas-a-pas-medias-communs.zip` in diesen Ordner: Es legt den Ordner `medias` an.

```bash
cd obs-studio-schritt-fuer-schritt-begleitmaterial-de
python3 scripts/installer_ressources.py --langue de
```

Das Skript **verändert OBS nicht**: Es schreibt die Sammlungen und Profile nach `a-importer/`, mit dem Medienpfad *Ihres* Computers. Anschließend importieren Sie sie selbst:

- eine Sammlung: Menü **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen...“, eine Datei aus `a-importer/collections/`, dann „Importieren“;
- ein Profil: Menü **Profil › Importieren...**, dann ein Ordner aus `a-importer/profils/`.

Verschieben Sie den Ordner des Begleitmaterials danach nicht mehr: Die Sammlungen verweisen auf seine Medien. Wenn Sie ihn verschieben, starten Sie das Skript erneut und importieren Sie noch einmal. Ohne Python stehen zwei weitere Methoden im Einsteigerleitfaden.

## Die Sammlungen

| Datei (in `collections/de/`) | Kapitel | Deutscher Name in OBS |
|---|---|---|
| `ch03-premier-enregistrement.json` | 3 | Schritt für Schritt — Erste Aufnahme |
| `ch04-projet-02-construire.json` | 4 (Projekt 2) | Schritt für Schritt — Aufbauen |
| `ch08-reglages-video.json` | 8 (Projekt 5) | Schritt für Schritt — Videoeinstellungen |
| `ch09-projet-04-composer.json` | 9 (Projekt 4) | Schritt für Schritt — Komponieren |
| `ch10-exercice-10-1-realiser.json` | 10 (Übung 10.1) | Schritt für Schritt — Regie |
| `ch11-projet-03-tutoriel.json` | 11 (Projekt 3) | Schritt für Schritt — Tutorial |
| `ch12-projet-08-diffuser.json` | 12 (Projekt 8) | Schritt für Schritt — Senden |
| `ch13-projets-06-07-studio.json` | 13 (Projekte 6 und 7) | Schritt für Schritt — Studio |
| `ch14-projet-09-automatiser.json` | 14 (Projekt 9) | Schritt für Schritt — Automatisieren |
| `ch15-exercice-15-1-a-reparer.json` | 15 (Übung 15.1) | Schritt für Schritt — Zu reparieren |
| `ch15-exercice-15-1-corrige.json` | 15 (Lösung der Übung 15.1) | Schritt für Schritt — Repariert |
| `ch16-projet-10-emission.json` | 16 (Projekt 10) | Schritt für Schritt — Sendung |

Jeder Name ist eindeutig, in jeder Sprache. Laut dem Code von OBS 33.0.3 ersetzt der Importer nie eine vorhandene Sammlung: Ist der Name schon vergeben, wählt er für die neue einen anderen.

Nach dem Import verlangen einige Quellen eine Auswahl, die die Datei nicht für Sie treffen kann (ein Fenster Ihres Bildschirms, die virtuelle Kamera): Das Projektblatt sagt es Ihnen (`projets/projet-NN.de.md`). Die Fensteraufnahmen verwenden die Quelle „macOS-Bildschirmaufnahme“: Unter Windows und Linux gibt es sie nicht, sie bleibt leer; ersetzen Sie sie durch die Fensteraufnahme Ihres Systems.

## Die Profile

| Ordner (in `profils/de/`) | Systeme | Verwendung |
|---|---|---|
| `PAP_Tutoriel_1080p30_x264` | Windows, macOS, Linux | Software-Demo, Diashow (Kapitel 3, 8, 11) |
| `PAP_Tutoriel_1080p30_Apple` | macOS | Gleiche Verwendung, Hardware-Encoder des Mac |
| `PAP_Mouvement_1080p60_x264` | Windows, macOS, Linux | Schnelle Bewegung, 60 Bilder pro Sekunde |
| `PAP_Mouvement_1080p60_Apple` | macOS | Gleiche Verwendung, Hardware-Encoder des Mac |
| `PAP_Pistes_separees_x264` | Windows, macOS, Linux | Projekt 5: Stimme und Musik auf drei Spuren (Kapitel 8) |
| `PAP_Emission_4pistes_x264` | Windows, macOS, Linux | Projekt 10: Aufnahme auf vier Spuren (Kapitel 16) |
| `PAP_Emission_4pistes_Apple` | macOS | Gleiche Verwendung, Hardware-Encoder des Mac |
| `PAP_Direct_local_x264` | Windows, macOS, Linux | Livestream an den lokalen Server (Kapitel 12 und 16) |
| `PAP_Direct_local_Apple` | macOS | Gleiche Verwendung, Hardware-Encoder des Mac |

In `profils/de/` beginnen die in OBS angezeigten Profilnamen mit „Schritt für Schritt —“, zum Beispiel „Schritt für Schritt — Tutorial 1080p30 (x264)“.

Das sind **gemessene Ausgangspunkte**, keine allgemeingültigen Einstellungen: Prüfen Sie immer die erste aufgenommene Datei. Die Einzelheiten jedes Profils (Encoder, Bitrate, Format, Spuren, Hardware) stehen in `documentation/PROFILS.de.md`. Kein Profil enthält einen Aufnahmeordner: OBS verwendet seinen eigenen (Filme oder Videos), es sei denn, Sie starten `installer_ressources.py --enregistrements ORDNER`. Keines enthält einen echten Streamschlüssel: Die Profile „Lokaler Livestream“ zielen nur auf den lokalen Server des Buchs, mit dem fiktiven Schlüssel `livre-obs-test`.

## Schrift der Sammlungen: DejaVu Sans

Die Texte der Sammlungen (Titel, Bauchbinden, Countdown) verwenden die freie Schrift **DejaVu Sans**, Schnitte Book und Bold. **Installieren Sie sie, bevor Sie eine Sammlung importieren.** In unserem Test unter macOS zeigt OBS bei einer fehlenden Schrift überhaupt nichts an: Die Titel blieben leer.

- **Wo Sie sie finden:** im Ordner `polices/` dieses Begleitmaterials (`DejaVuSans.ttf` und `DejaVuSans-Bold.ttf`, Version 2.34, mit ihrer Lizenz). Sie wird auch vom DejaVu-Projekt veröffentlicht: <https://dejavu-fonts.github.io>.
- **macOS:** Doppelklicken Sie auf jede `.ttf`-Datei und klicken Sie dann in der Schriftsammlung auf „Installieren“. Starten Sie OBS neu.
- **Windows**: Rechtsklick auf jede `.ttf`-Datei › „Installieren“. Starten Sie OBS neu.
- **Linux**: DejaVu Sans gehört zum Lieferumfang der meisten Distributionen (zum Beispiel das Paket `fonts-dejavu-core` unter Debian und Ubuntu). Andernfalls kopieren Sie die Dateien nach `~/.local/share/fonts`. Starten Sie OBS neu.
- **Prüfen:** Importieren Sie die Sammlung von Projekt 2; der Titel „Donnerstags-Workshop“ muss erscheinen.

Die Schrift wird unter der Bitstream-Vera-Lizenz mit den Arev-Ergänzungen verbreitet; die Änderungen des DejaVu-Projekts sind gemeinfrei. Die Tests des Buchs wurden mit Version 2.34 durchgeführt; die Website des Projekts veröffentlicht Version 2.37. Die in `polices/` mitgelieferten Dateien sind die der Version 2.34, unverändert, zusammen mit ihrem Lizenzhinweis (`polices/LICENSE-DejaVu.txt`), der sie in jeder Kopie begleiten muss.

## Die Werkzeuge, Kapitel für Kapitel

Alle Befehle werden im Hauptordner des Begleitmaterials gestartet. Ersetzen Sie `MON-FICHIER` durch den Namen Ihrer Aufnahme. Jedes Prüfskript zeigt mit `--langue de` „BESTANDEN“ an oder erklärt, was fehlt („PRÜFEN“); Rückgabewert 0, wenn die Prüfung bestanden ist, sonst 1. `--help` zeigt die Anleitung jedes Skripts an.

| Kapitel | Befehl |
|---|---|
| 3 | `python3 scripts/verifier_enregistrement.py MON-FICHIER.mov --duree-min 55 --langue de` |
| 3 | `python3 scripts/fenetre_demonstration.py --langue de` (die aufzunehmende Aufgabenliste, in einem kleinen Fenster; sonst öffnen Sie `medias/CH03/demonstration.html`) |
| 6, 7 | `python3 scripts/mesurer_niveaux.py MON-FICHIER.mov --crete-max -6 --langue de` (Spitzenpegel, Lautheit, Grundrauschen) |
| 6 | `python3 scripts/mesurer_decalage.py MON-FICHIER.mov --langue de` (Klappe: Versatz Ton − Bild) |
| 8 | `python3 scripts/verifier_enregistrement.py MON-FICHIER.mkv --resolution 1920x1080 --ips 30 --langue de` |
| 8 | `python3 scripts/verifier_pistes.py MON-FICHIER.mkv --langue de` (Projekt 5: drei getrennte Spuren) |
| 9 | `python3 scripts/comparer_images.py MON-IMAGE.png medias/CH09/image-cible-prj04.fr.png --langue de` (Projekt 4) |
| 10 | `python3 scripts/verifier_sequence.py MON-FICHIER --ordre 1 3 2 5 4 --langue de` (Übung 10.1) |
| 11 | `python3 scripts/application_demonstration.py --position 960x600+200+150 --langue de` (der aufzunehmende Rechner) |
| 11 | `python3 scripts/verifier_publication.py MON-FICHIER.mp4 --duree 150 210 --chapitres-min 5 --langue de` (Projekt 3) |
| 12 | `python3 scripts/horloge.py --langue de` (die aufzunehmende Uhr) |
| 12 | `python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --definition 1920x1080 --ips 30 --debit 3500 4500 --langue de` (Projekt 8) |
| 15 | `python3 scripts/lire_journal.py --langue de`; `python3 scripts/lire_journal.py FICHIER.txt --anonymiser copie.txt --langue de` |
| 15 | `python3 scripts/verifier_collection.py COLLECTION.json --langue de` (absolute Pfade, fehlende Dateien, Geräte, unbekannte Typen) |
| 16 | `python3 scripts/verifier_emission.py MON-EMISSION.mov --deroule deroule.json --langue de` (Projekt 10) |

**Der lokale Server (Kapitel 12):** siehe [`serveur/LISEZMOI-SERVEUR.fr.md`](serveur/LISEZMOI-SERVEUR.fr.md) (auf Französisch). MediaMTX wird nicht mitgeliefert: Sie laden es von seiner offiziellen Seite herunter.

**Automatisieren (Kapitel 14):** Aktivieren Sie den WebSocket-Server von OBS **mit Authentifizierung** und dann, im Ordner `automatisation/de/` (deutsche Fassungen der Programme):

```bash
python3 -m venv .venv && source .venv/bin/activate && python -m pip install websockets
read -s OBS_WS_PASSWORD        # collez le mot de passe (rien ne s'affiche), Entrée
export OBS_WS_PASSWORD
python ex01_verifier.py
```

Der Kommentar in der zweiten Zeile bedeutet: Fügen Sie das Passwort ein (es wird nichts angezeigt) und drücken Sie die Eingabetaste.

Das Passwort steht in keiner Datei. Standardmäßig verbinden sich die Programme mit `localhost`, Port `4455`; die Variablen `OBS_WS_HOST` und `OBS_WS_PORT` ändern diese Werte (siehe `commun.py`). Deaktivieren Sie den WebSocket-Server nach der Verwendung. Projekt 9: Vervollständigen Sie `prj09_enregistrement.py` und starten Sie dann `PRJ09_CONDUCTEUR=../conducteur.de.json python -m pytest ../tests -v` (OBS geöffnet, Server aktiv); die Tests führen die Lösung aus, um Ihre eigene Fassung zu testen, setzen Sie zusätzlich `PRJ09_SCRIPT=prj09_enregistrement.py` vor den Befehl. Projekt 10 (optional): `python prj10_conducteur.py ../conducteur-emission.de.json deroule.json`, mit `--diffuser` für den Livestream an den lokalen Server.

## Die Medien neu erzeugen (optional)

Die Medien werden mitgeliefert. Die Skripte `scripts/generer_medias_*.py` erzeugen sie neu; die meisten sind mit dem Manifest identisch (SHA-256-Prüfsumme). Die Videos nicht immer: Der animierte Hintergrund von FFmpeg (`gradients`) ändert sich von einem Durchlauf zum nächsten. Die Messungen im Buch beziehen sich auf die mitgelieferten Dateien. Diese Skripte brauchen FFmpeg und die Bibliothek Pillow. `generer_medias_ch08.py` verwendet die Schrift DejaVu Sans: Geben Sie ihren Ordner in der Variablen `DEJAVU_DIR` an (standardmäßig der von TinyTeX unter macOS).

## Sicherheit und Datenschutz

- Kein Skript in `scripts/` öffnet einen Netzwerkport oder liest ein Passwort. Die Programme in `automatisation/` verbinden sich mit dem WebSocket-Server von OBS und lesen sein Passwort aus der Variablen `OBS_WS_PASSWORD`, nie aus einer Datei.
- Der WebSocket-Server von OBS lauscht auf allen Schnittstellen des Computers: Behalten Sie die Authentifizierung bei, öffnen Sie seinen Port nicht zum Internet und deaktivieren Sie ihn nach der Verwendung.
- Die Sammlungen enthalten keinen persönlichen Pfad, die Profile keinen echten Streamschlüssel. Fügen Sie so etwas nie in eine Datei ein, die Sie weitergeben.
- Bevor Sie ein Log von OBS weitergeben, erstellen Sie eine anonymisierte Kopie (`lire_journal.py --anonymiser`) und lesen Sie sie durch.

## Lizenzen

Siehe [LIZENZEN.md](LIZENZEN.md): MIT für die Skripte, CC0 1.0 für die eigenen Medien und die Konfigurationsdateien, CC BY 4.0 für die Lösungen und die Praxisblätter. Vollständige Texte in `LICENSES/`.

## Aktualisierungen und Fehler

Die Änderungen von OBS nach Version 33.0.3 und die Korrekturen des Buchs stehen in [`mises-a-jour/`](mises-a-jour/) (`MISES-A-JOUR.de.md`, `ERRATA.de.md`).
