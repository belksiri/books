# Lizenzen

> MIT für die Skripte, CC0 1.0 für die eigenen Medien, an denen der Autor die Rechte hält, CC BY 4.0 für die Lösungen. Die vollständigen Texte der drei Lizenzen stehen im Ordner [`LICENSES/`](LICENSES/).

| Bestandteil | Lizenz | Text |
|---|---|---|
| Python- und Lua-Skripte (`scripts/`, `automatisation/`, `scripts-obs/`), HTML-Demoseiten (`medias/CH03/`, `CH05/`, `CH11/`), Serverkonfiguration (`serveur/mediamtx-livre.yml`) | MIT | [`LICENSES/MIT.txt`](LICENSES/MIT.txt) |
| Demomedien (`medias/`, außer den HTML-Seiten) | CC0 1.0 | [`LICENSES/CC0-1.0.txt`](LICENSES/CC0-1.0.txt) |
| Sammlungen, Profile, Vorlagen, Textdateien, Ablaufpläne (`collections/`, `profils/`, `modeles/`, `chaines/`, `automatisation/*.json`) | CC0 1.0 | [`LICENSES/CC0-1.0.txt`](LICENSES/CC0-1.0.txt) |
| Lösungen (`corriges/`), Blätter zum Ausdrucken (`fiches/`), Leitfäden und Dokumentation (`demarrage/`, `documentation/`, `exercices/`, `projets/`, `mises-a-jour/`, Dateien `LISEZMOI` und `LIESMICH`) | CC BY 4.0 | [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt) |
| Kurzreferenz des Buchs (`fiches/memento.de.pdf`), Auszug aus dem Buch | Alle Rechte vorbehalten; kostenlose Weitergabe mit dem Begleitmaterial (Entscheidung des Autors) | — |

Jedes Skript trägt den Kopf `SPDX-License-Identifier: MIT`. Copyright © 2026 LHAS BØTI.

**Hinweis für die Weiterverwendung einer Lösung oder eines Blatts:** „Lösungen aus *OBS Studio — Schritt für Schritt*, © 2026 LHAS BØTI, Lizenz CC BY 4.0.“

## Medien

Alle Medien sind **eigene Werke**, für das Buch per Programm erzeugt (`scripts/generer_medias_*.py`, mit FFmpeg und Pillow): keine reale Person, keine echte Stimme, keine Musik, kein Bild und kein Video aus fremder Quelle. Ihre Herkunft, ihr Erzeugungsbefehl und ihre SHA-256-Prüfsumme stehen in den Manifesten `medias/CHnn/manifeste-medias-CHnn.json` und in `documentation/MEDIAS.de.md`.

In einigen Bildern gerenderte Schriften: DejaVu Sans (Lizenz Bitstream Vera und Arev); Aileron, mit Pillow ausgeliefert (gemeinfrei, CC0). Die HTML-Seiten und die Demofenster (`scripts/application_demonstration.py`, `fenetre_demonstration.py`) betten keine Schrift ein: Sie verwenden die des Systems der Leserin oder des Lesers. Die Lizenz einer Schrift bezieht sich auf ihre Dateien, nicht auf den in einem Bild angezeigten Text; dieser Punkt ist vor der Veröffentlichung **vom Autor noch zu bestätigen**.

## Nicht mitgelieferte Software und Schriften

Diese Bestandteile werden **nicht** weiterverbreitet: Leserinnen und Leser beschaffen sie selbst aus ihrer offiziellen Quelle.

| Bestandteil | Lizenz | Verwendet für |
|---|---|---|
| OBS Studio 33.0.3 | GPL-2.0-or-later | Das ganze Buch |
| Schrift DejaVu Sans 2.34 (in `polices/` mitgeliefert) | Bitstream Vera und Arev; Änderungen von DejaVu gemeinfrei | Texte der Sammlungen |
| MediaMTX 1.23.0 | MIT | Lokaler Server aus Kapitel 12 |
| Python-Bibliothek `websockets` 17.4 | BSD-3-Clause | `automatisation/` (Kapitel 14 und 16) |
| FFmpeg | LGPL-2.1-or-later oder GPL, je nach Kompilierung | Prüfskripte, Erzeugung der Medien |
| Pillow | MIT-CMU (HPND) | Erzeugung der Bilder (optional) |

Die Schrift DejaVu Sans 2.34 wird in `polices/` mitgeliefert, unverändert, mit ihrem ursprünglichen Lizenzhinweis (`polices/LICENSE-DejaVu.txt`). Sie wird nicht allein verkauft: Sie begleitet kostenlos die übrigen Ressourcen.

## Beschriftungen von OBS Studio

Die Namen der Quellen und Filter in den Sammlungen (`chaines/`) übernehmen kurze Beschriftungen aus den Übersetzungsdateien von OBS Studio 33.0.3 (GPL-2.0-or-later), damit die Sammlungen zur Oberfläche passen. Dieser Punkt ist vor der Veröffentlichung **vom Autor prüfen zu lassen**.

## Marken

„OBS“ und „OBS Studio“ sind Marken ihrer Inhaber. Dieses Begleitmaterial und das Buch werden vom OBS Project weder veröffentlicht noch genehmigt noch geprüft.
