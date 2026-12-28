# Einsteigerleitfaden: das Begleitmaterial installieren und verwenden

Dieser Leitfaden setzt nur voraus, dass Sie einen Ordner öffnen und ein Programm starten können. Er umfasst zehn Schritte; jeder endet mit **Prüfen**: Das sollten Sie sehen, bevor Sie weitermachen.

> **Systeme.** Die praktischen Prüfungen wurden unter **macOS** (Apple Silicon) mit **OBS Studio 33.0.3** durchgeführt; die Hinweise für Windows und Linux stützen sich auf die offizielle Dokumentation und den Quellcode von OBS.

## Schritt 1 – Die Ressourcen beschaffen

Das deutsche Begleitmaterial besteht aus drei Archiven:

- **das vollständige Begleitmaterial** (`obs-studio-schritt-fuer-schritt-begleitmaterial-de.zip`): alle Kapitel, mit den deutschen Anleitungen, Sammlungen und Profilen, aber ohne die Medien;
- **die gemeinsamen Medien** (`obs-studio-pas-a-pas-medias-communs.zip`): die Vorführmedien, für alle Sprachen des Buchs dieselben;
- **ein Ordner pro Projekt** (`obs-studio-schritt-fuer-schritt-projekt-01-de.zip` bis `obs-studio-schritt-fuer-schritt-projekt-10-de.zip`): ein einzelnes Projekt, ohne Python in OBS importierbar, sobald die gemeinsamen Medien darin entpackt sind.

Die Download-Adresse steht am Anfang des Buchs. Mit der Datei `SHA256SUMS.txt`, die neben den Archiven veröffentlicht wird, können Sie prüfen, ob ein Archiv unversehrt ist:

```bash
shasum -a 256 -c SHA256SUMS.txt                 # macOS, Linux
certutil -hashfile obs-studio-schritt-fuer-schritt-begleitmaterial-de.zip SHA256    # Windows: mit der Datei vergleichen
```

**Prüfen:** Der Befehl zeigt für das heruntergeladene Archiv `OK` an.

## Schritt 2 – Entpacken

Doppelklicken Sie auf das Archiv (macOS, Windows) oder geben Sie `unzip obs-studio-schritt-fuer-schritt-begleitmaterial-de.zip` ein (Linux). Legen Sie den entstandenen Ordner **an einem endgültigen Ort** ab, zum Beispiel in Ihren Dokumenten: Die Sammlungen merken sich den Speicherort der Medien.

Legen Sie dann `obs-studio-pas-a-pas-medias-communs.zip` **in** diesen Ordner und entpacken Sie es dort (Doppelklick oder `unzip obs-studio-pas-a-pas-medias-communs.zip`): Es legt den Ordner `medias` an. Unter Windows schlägt „Alle extrahieren“ einen neuen Ordner mit dem Namen des Archivs vor: Wählen Sie stattdessen den Ordner des Begleitmaterials selbst.

Vermeiden Sie einen synchronisierten Ordner, dessen Dateien nicht immer auf der Festplatte liegen (Speicherung „bei Bedarf“): OBS könnte die Medien nicht lesen.

**Prüfen:** Der Ordner enthält `LIESMICH.md`, `collections`, `medias`, `profils` und `scripts`.

## Schritt 3 – OBS Studio installieren

Installieren Sie OBS Studio von seiner offiziellen Website, <https://obsproject.com>. Das Buch beschreibt Version **33.0.3**. Kapitel 2, „OBS Studio installieren und Berechtigungen erteilen“, beschreibt ausführlich die Installation, den ersten Start und die Berechtigungen von macOS.

**Prüfen:** Die Titelleiste des OBS-Fensters beginnt mit „OBS 33.0.3“.

## Schritt 4 – Die Schrift DejaVu Sans installieren

Die Texte der Sammlungen verwenden die freie Schrift **DejaVu Sans**. Ohne sie zeigt OBS in unserem Test unter macOS **nichts** an: Die Titel bleiben leer.

1. Laden Sie die Schrift von der Website des DejaVu-Projekts herunter, <https://dejavu-fonts.github.io>. Die Dateien `DejaVuSans.ttf` und `DejaVuSans-Bold.ttf` genügen.
2. Installieren Sie sie:
   - **macOS**: Doppelklicken Sie auf jede Datei und klicken Sie dann in der Schriftsammlung auf „Installieren“;
   - **Windows**: Rechtsklick auf jede Datei › „Installieren“;
   - **Linux**: Sie ist oft schon vorhanden (Paket `fonts-dejavu-core` unter Debian und Ubuntu); andernfalls kopieren Sie die Dateien nach `~/.local/share/fonts`.
3. Beenden Sie OBS, falls es geöffnet ist, und starten Sie es dann neu.

**Prüfen:** In Schritt 6 erscheint der Titel „Donnerstags-Workshop“ von Projekt 2.

## Schritt 5 – Ein Profil importieren

Ein **Profil** enthält die Ausgabeeinstellungen: Auflösung, Bilder pro Sekunde, Encoder, Format, Spuren. Der Ordner `profils/de/` bietet neun davon an (die anderen Sprachen stehen in den anderen Ausgaben des Begleitmaterials).

1. Wählen Sie das Profil: Die Variante **x264** funktioniert auf allen Systemen; die Variante **Apple** verwendet den Hardware-Encoder des Mac und ist nur unter macOS nutzbar. Die Tabelle in `documentation/PROFILS.de.md` nennt die Verwendung jedes Profils.
2. In OBS: Menü **Profil › Importieren...** und wählen Sie dann den **Ordner** des Profils (zum Beispiel `PAP_Tutoriel_1080p30_x264`), nicht eine Datei darin.
3. Öffnen Sie es: Menü **Profil**, dann sein Name („Schritt für Schritt — Tutorial 1080p30 (x264)“).

Das Profil enthält keinen Aufnahmeordner: OBS legt die Videos in seinem üblichen Ordner ab (Filme oder Videos). Um einen anderen zu wählen: Schaltfläche „Einstellungen“, Registerkarte „Ausgabe“.

**Prüfen:** Die Registerkarte „Video“ der Einstellungen zeigt 1920x1080 und die Bildrate des Profils an.

## Schritt 6 – Eine Szenensammlung importieren

Eine **Sammlung** enthält die Szenen, Quellen, Filter und Übergänge einer Übung oder eines Projekts. Drei Methoden stehen zur Wahl; alle führen zum selben Ergebnis.

### Methode A – mit Python (empfohlen für das vollständige Begleitmaterial)

```bash
cd obs-studio-schritt-fuer-schritt-begleitmaterial-de
python3 scripts/installer_ressources.py --langue de
```

Das Skript schreibt nach `a-importer/collections/` eine Kopie jeder Sammlung, die auf die Medien in **Ihrem** Ordner verweist. Es verändert OBS nicht. Dann in OBS: Menü **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen...“, wählen Sie eine Datei aus `a-importer/collections/` und dann „Importieren“.

Python 3 ist auf den meisten Linux-Systemen vorinstalliert; unter macOS bietet der erste Befehl `python3` an, die Entwicklerwerkzeuge von Apple zu installieren; unter Windows installieren Sie es von <https://www.python.org>. `python3 scripts/installer_ressources.py --liste` zeigt die verfügbaren Sammlungen an.

### Methode B – ohne Python: der Ordner eines Projekts

Entpacken Sie das Archiv des Projekts, zum Beispiel `obs-studio-schritt-fuer-schritt-projekt-02-de.zip`, und entpacken Sie dann das gemeinsame Medienarchiv (`obs-studio-pas-a-pas-medias-communs.zip`) in den Ordner des Projekts. In OBS: **Szenensammlung › Importieren...**, Schaltfläche „Durchsuchen...“, wählen Sie die `.json`-Datei Ihrer Sprache **im Hauptverzeichnis dieses Ordners** (zum Beispiel `ch04-projet-02-construire.de.json`) und dann „Importieren“.

Die Medien werden über Pfade angegeben, die mit `./medias/` beginnen. Laut dem Code des Importers von OBS 33.0.3 werden diese Pfade dem Ordner der importierten Datei zugeordnet: OBS findet die Medien ohne weitere Einstellung. Wenn Sie den Ordner später verschieben, importieren Sie erneut.

### Methode C – ohne Python: das vollständige Begleitmaterial

1. In OBS: **Szenensammlung › Importieren...**, „Durchsuchen...“, eine Datei aus `collections/de/`, dann „Importieren“.
2. Öffnen Sie die Sammlung im Menü **Szenensammlung**. OBS zeigt das Fenster „Fehlende Dateien“ an: Die Medien sind als „Fehlt“ markiert, weil die Datei noch nicht weiß, wo Ihr Ordner liegt.
3. Klicken Sie auf „Ordner durchsuchen …“ und wählen Sie dann den Ordner `medias` des Begleitmaterials. OBS sucht jede Datei anhand ihres Namens, im Ordner und in seinen Unterordnern.
4. Prüfen Sie, dass alle Zeilen auf „Gefunden“ stehen, und klicken Sie dann auf „Übernehmen“.

Nur eine Vorsichtsmaßnahme: Die Datei `voix-demo-30s.wav` gibt es in `medias/CH06/` und in `medias/CH08/`, mit zwei unterschiedlichen Inhalten. Für die Sammlung zu Kapitel 8 wählen Sie in Schritt 3 direkt den Ordner `medias/CH08`. Öffnet sich das Fenster nicht von selbst, zeigt das Menü **Szenensammlung › Auf fehlende Dateien prüfen** es an.

**Prüfen (alle Methoden):** Die Sammlung erscheint im Menü **Szenensammlung** mit ihrem Namen („Schritt für Schritt — Aufbauen“ für Projekt 2); ihre Szenen werden angezeigt; keine Quelle ist durchgestrichen oder leer, außer denen aus Schritt 7.

## Schritt 7 – Die Einstellungen abschließen, die von Ihrem Computer abhängen

Eine Sammlung kann für Sie weder ein Fenster Ihres Bildschirms noch ein Gerät auswählen. Das Blatt jedes Projekts (`projets/projet-NN.de.md`) sagt, was zu tun ist; zusammengefasst:

- **eine Fensteraufnahme** („Demo-Aufnahme“, „Aufnahme der Anwendung“, „Uhr“): Öffnen Sie zuerst das aufzunehmende Fenster (Demoseite, Rechner, Uhr) und wählen Sie es dann in den Eigenschaften der Quelle aus;
- **die virtuelle Kamera** („Rückkanal“, Projekt 6): Starten Sie die virtuelle Kamera und wählen Sie dann in den Eigenschaften der Quelle das Gerät „OBS Virtual Camera“.

Unter Windows und Linux verwenden die Fensteraufnahmen der Sammlung die macOS-Quelle, die es auf diesen Systemen nicht gibt: Sie bleiben leer. Fügen Sie stattdessen die Fensteraufnahme Ihres Systems hinzu (Kapitel 3, „Die erste Aufnahme in zwanzig Minuten“).

**Prüfen:** Die Vorschau von OBS zeigt das erwartete Bild (vergleichen Sie es mit der Abbildung im Buch).

## Schritt 8 – Die Medien finden

Die Medien liegen in `medias/` (aus dem gemeinsamen Medienarchiv), ein Ordner pro Kapitel (`medias/CH05/` …). Die Datei `documentation/MEDIAS.de.md` nennt zu jedem Medium: Beschreibung, Dauer, Auflösung, Größe, Prüfsumme und die Projekte, die es verwenden. Alle sind eigene, freie Werke (CC0 1.0): Sie dürfen sie in Ihren eigenen Videos zeigen.

**Prüfen:** `medias/CH08/demo-ch08-1080p60-20s.mp4` lässt sich in einem Videoplayer abspielen.

## Schritt 9 – Eine Übung machen und das Ergebnis prüfen

1. Lesen Sie die Übung im Buch und dann ihre Zeile in `exercices/EXERCICES.de.md`: Ressourcen, Erfolgskriterium, Lösung.
2. Machen Sie die Übung und starten Sie dann das angegebene Prüfskript, im Hauptordner des Begleitmaterials. Zum Beispiel in Kapitel 3:

   ```bash
   python3 scripts/verifier_enregistrement.py ~/Movies/MON-FICHIER.mov --duree-min 55 --langue de
   ```

   Es zeigt „BESTANDEN“ an oder erklärt, was fehlt („PRÜFEN“). Sie brauchen **FFmpeg** (`ffprobe`): <https://ffmpeg.org>; unter macOS `brew install ffmpeg`, wenn Sie Homebrew verwenden.
3. Ohne Python prüfen Sie das Erfolgskriterium des Buchs von Hand: Die meisten lassen sich mit bloßem Auge oder in den **Einstellungen** prüfen.

**Prüfen:** Das Ergebnis entspricht dem Erfolgskriterium der Übung.

## Schritt 10 – Die Lösung lesen

Die Lösungen liegen in `corriges/CHnn/`, eine Datei pro Kapitel: `corriges-CHnn.de.md` auf Deutsch (die französische Fassung steht im französischen Begleitmaterial). Jede nennt das Vorgehen, das erwartete Ergebnis und die häufigen Fehler. Lesen Sie sie **nachdem** Sie es selbst versucht haben: Aus einem selbst gefundenen Fehler lernt man mehr. Die mit einem Projekt gelieferte Sammlung ist ebenfalls eine Lösung: Öffnen Sie sie neben Ihrer eigenen, um zu vergleichen.

## Unterschiede zwischen den Systemen

| Punkt | macOS (ausprobiert) | Windows (laut Dokumentation) | Linux (laut Dokumentation) |
|---|---|---|---|
| Profile | x264 und Apple | x264; Hardware-Encoder NVENC, AMF oder QuickSync je nach Grafikkarte | x264; Hardware-Encoder je nach Grafikkarte und Treibern |
| Fensteraufnahme | „macOS-Bildschirmaufnahme“, Berechtigung „Bildschirm- & Systemaudioaufnahme“ | Fensteraufnahme von Windows | Bildschirmaufnahme über PipeWire (Wayland) oder Fensteraufnahme über Xcomposite (X11) |
| Virtuelle Kamera | Systemerweiterung, muss erlaubt werden | integriert | Modul `v4l2loopback` |
| Python-Befehl | `python3` | `py` oder `python` | `python3` |
| Virtuelle Umgebung aktivieren (Kapitel 14) | `source .venv/bin/activate` | `.venv\Scripts\activate` | `source .venv/bin/activate` |

Die Quellen von Windows und Linux werden nach dem Quellcode von OBS 33.0.3 beschrieben; ihr genauer Name in Ihrer Oberfläche kann abweichen.

## Wenn etwas nicht klappt

| Symptom | Wahrscheinliche Ursache | Was tun |
|---|---|---|
| Die Titel bleiben leer | DejaVu Sans fehlt | Schritt 4, dann OBS neu starten |
| Fenster „Fehlende Dateien“ | Sammlung ohne Python importiert (Methode C) oder Ordner verschoben | „Ordner durchsuchen …“ › `medias`; oder `installer_ressources.py` erneut starten und noch einmal importieren |
| Eine Fensteraufnahme ist schwarz | Fenster noch nicht gewählt oder Aufnahmeberechtigung verweigert | Schritt 7; Kapitel 2 für die Berechtigungen von macOS |
| `python3: command not found` (oder eine entsprechende Meldung in Ihrer Sprache) | Python nicht installiert | Schritt 6, Methode A; oder Methoden B und C, ohne Python |
| `ffprobe introuvable` | FFmpeg nicht installiert | Schritt 9 |
| Das Profil erscheint nicht | Datei statt Ordner gewählt | Schritt 5: Wählen Sie den Ordner des Profils |

Kapitel 15 des Buchs, „Leistung, Fehlersuche und Sicherung“, ist der Fehlersuche gewidmet; `python3 scripts/verifier_collection.py COLLECTION.json --langue de` meldet die absoluten Pfade, die fehlenden Dateien und die unbekannten Quelltypen einer Sammlung.
