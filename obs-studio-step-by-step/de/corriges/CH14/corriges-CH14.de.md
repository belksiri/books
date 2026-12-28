# Kapitel 14 – Lösungen

Lösungen der Übungen 14.1 und 14.2 und des Projekts 9 („Plugins und Automatisierung mit WebSocket und Python“). Texte unter Lizenz CC BY 4.0; Skripte unter Lizenz MIT (Kopf jeder Datei). Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, obs-websocket 5.7.6, Python 3.12, websockets 17.4.

Passwort des WebSocket-Servers: nie in einer Datei. Die Skripte lesen es aus der Variablen `OBS_WS_PASSWORD` (Abschnitt 14.4).

---

## Übung 14.1 – Ein Plugin vor der Installation bewerten

Ausgefüllte Prüfliste für Advanced Scene Switcher, **ohne es zu installieren**. Seiten abgerufen am 25.12.2026. Eine Prüfliste ist datiert: Erstellen Sie sie vor jeder Installation neu.

| Kriterium | Was festgestellt wurde | Quelle | Warnsignal? |
|---|---|---|---|
| Herkunft | Ressourcenseite im Forum von OBS (`obsproject.com/forum/resources/advanced-scene-switcher.395/`) und Repository des Autors (`github.com/WarmUpTill/SceneSwitcher`), gegenseitig verlinkt | Forum, Repository | nein |
| Lizenz | GPL-2.0 (Datei `LICENSE` des Repositorys) | Repository | nein |
| Pflege | Version 1.37.2 vom 1. November 2026, als „Latest“ markiert | Seite der Versionen, Forum | nein |
| Kompatibilität | Mindestversion von OBS: 31.1.1. macOS-Paket „universal“ (Apple Silicon und Intel). Windows x64: Installationsprogramm; getrennte Archive für OBS 32 und älter. Linux x86_64: Ubuntu 24.04 und 26.04 oder Flatpak | Seite der Versionen, Forum, Wiki „Installation“ | nein, für OBS 33.0.3 unter macOS |
| Deinstallation | Kein veröffentlichtes Verfahren: weder im README noch im Wiki „Installation“ noch auf der Startseite des Wikis | README, Wiki | **ja, leicht** |

**Fazit:** auf der Konfiguration des Buchs installierbar, unter einer Bedingung. Notieren Sie vor der Installation, wo das Installationsprogramm `.pkg` das Plugin ablegt. Unter macOS ist das der Plugin-Ordner aus Abschnitt 14.2. Wer diesen Ordner löscht, deinstalliert das Plugin. Tun Sie das bei geschlossenem OBS und starten Sie OBS dann im abgesicherten Modus neu, um zu prüfen, ob es ohne das Plugin startet.

**Was die Lösung nicht sagt:** Das Plugin wurde nicht installiert. Seine Funktionsweise, seine Auswirkung auf die Leistung und die Qualität seiner Übersetzungen sind nur aus seiner Dokumentation bekannt.

**Akzeptierte Varianten:** jedes Plugin, sofern jede Zeile eine datierte Angabe mit ihrer Quelle enthält. „Abwarten“ ist ein gutes Fazit, zum Beispiel wenn die letzte Version älter als ein Jahr ist oder Ihre OBS-Version nicht genannt wird.

---

## Übung 14.2 – Eine Aufnahme überwachen

**Lösung:** `corriges/CH14/de/exr1402_surveiller.py` (28 Zeilen, Lizenz MIT). Das Prinzip:

1. `GetRecordStatus`: Läuft keine Aufnahme, schreibt das Programm „Aucun enregistrement en cours.“ (keine Aufnahme aktiv) und gibt die Kontrolle zurück (Code 1).
2. Es merkt sich beim Start die Zähler von `GetStats`.
3. Alle 5 s zeigt es `outputTimecode` und die verlorenen Bilder **seit dem Start** an, beim Rendering und bei der Kodierung, als Differenz zu den Anfangszählern.
4. Es endet, wenn `outputActive` auf falsch wechselt, und schreibt „Enregistrement arrêté.“ (Aufnahme beendet).

**Test des Autors (bestanden):**

```
00:00:00  rendu 0  encodage 0
00:00:05  rendu 0  encodage 0
00:00:10  rendu 0  encodage 0
Enregistrement arrêté.
```

(Tatsächliche Ausgabe des Skripts, auf Französisch: „rendu“ = Rendering, „encodage“ = Kodierung.)

Ohne laufende Aufnahme schrieb das Programm „Aucun enregistrement en cours.“ in die Fehlerausgabe, mit dem Rückgabewert 1.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Die Zähler zeigen von Anfang an Tausende Bilder | Gesamtwerte seit dem Start von OBS | Ziehen Sie die beim Programmstart abgelesenen Werte ab |
| Das Programm hält nie an | Es liest `outputActive` nicht erneut | Lesen Sie `GetRecordStatus` bei jedem Durchlauf neu |
| „Connexion refusée“ (Verbindung abgelehnt) | Variable `OBS_WS_PASSWORD` fehlt | `read -s`, dann `export` im selben Terminal |

---

## Projekt 9 – Eine automatisierte Aufnahme mit Bericht

**Lösung:** `corriges/CH14/de/prj09_enregistrement.py`. Das Skript für die Leserinnen und Leser, `automatisation/de/prj09_enregistrement.py`, enthält drei Zeilen „ZU ERGÄNZEN“ („À COMPLÉTER“ in der französischen Fassung).

**Kontrolle des Autors (T-PRJ09, bestanden):** Die Sammlung „Pas à pas — Automatiser“ (deutsch: „Schritt für Schritt — Automatisieren“) wurde in jeder der fünf Sprachen des Begleitmaterials geladen, mit der Oberfläche von OBS in derselben Sprache. `python -m pytest tests -v` ergab in jeder Sprache „3 passed“, und die Dauer im Bericht lag zwischen 28,03 und 28,08 s.

Ein Auszug aus einem Bericht und die Ausgabe von `verifier_rapport.py` stehen im Kapitel (Abschnitt 14.8). Der Bericht enthält nie den vollständigen Pfad des Videos.

**Skript ohne Vervollständigung gestartet** (derselbe Test, auf Französisch): Das Programm brach nach 38 s ab, mit dem Rückgabewert 1 und der Meldung „L'enregistrement n'a pas changé d'état à temps.“ (Die Aufnahme hat ihren Zustand nicht rechtzeitig geändert.) Fünf Sekunden später war keine Aufnahme aktiv: Das Sicherheitsnetz hat seine Aufgabe erfüllt. Diese Meldung stammt aus der Zeile „À COMPLÉTER (3)“: Ohne `StopRecord` endet die Aufnahme nicht, und das Programm beendet sie selbst, bevor es sich beendet.
