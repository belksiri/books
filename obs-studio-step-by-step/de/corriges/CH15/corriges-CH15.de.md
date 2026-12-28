# Kapitel 15 – Lösungen

Lösungen der Übungen 15.1 und 15.2 („Leistung, Fehlersuche und Sicherung“). Lizenz CC BY 4.0. Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Tonpegel über obs-websocket gelesen (`InputVolumeMeters`), nicht mit dem Kopfhörer.

---

## Übung 15.1 – Eine fehlerhafte Sammlung reparieren

**Lösung:** die Sammlung `collections/de/ch15-exercice-15-1-corrige.json`. Die zu reparierende Sammlung, `collections/de/ch15-exercice-15-1-a-reparer.json`, ist daraus durch fünf absichtliche Fehler abgeleitet, einen pro Symptom aus dem Kapitel.

| # | Symptom | Ursache | Diagnose | Reparatur | Prüfung |
|---|---|---|---|---|---|
| 1 | Fenster „Fehlende Dateien“; schwarzer Hintergrund in „Kurs“ | Falscher Dateiname: `fond_cours.png` statt `fond-cours.png` | `verifier_collection.py`: „fichier introuvable sur ce poste“ (Datei auf diesem Rechner nicht gefunden) | Wählen Sie `fond-cours.png` (Ordner `medias/CH09`) | Die Sammlung öffnet sich ohne das Fenster; der Hintergrund ist sichtbar |
| 2 | Aufnahmebereich leer | „Aufnahme der Vorführung“: kein Fenster gewählt (`window = 0`): Eine Fensteraufnahme muss auf einem anderen Computer immer neu gewählt werden | Eigenschaften der Aufnahme; `verifier_collection.py` meldet die Fensterkennung | Wählen Sie das gewünschte Fenster | Das Fenster erscheint und folgt seinen Änderungen |
| 3 | Keine Stimme | Quelle „Kursstimme“ stummgeschaltet | Die Pegelanzeige bewegt sich nicht; das Stummschaltsymbol ist aktiv | Heben Sie die Stummschaltung auf | Die Pegelanzeige bewegt sich |
| 4 | Stimme übersteuert, sobald die Stummschaltung aufgehoben ist | Filter „Verstärkung“ mit +24 dB auf der Stimme | Der Spitzenpegel erreicht das obere Ende der Pegelanzeige | Löschen Sie den Filter oder setzen Sie ihn auf 0 dB zurück | Spitzen unter −3 dB |
| 5 | Stimme hinter dem Bild | Synchronisationsausgleich von 400 ms auf der Stimme | Erweiterte Audioeigenschaften: Spalte „Synchronisationsausgleich“ | Setzen Sie 0 ms | Bild und Ton stimmen überein (Methode aus Kapitel 6) |

**Test des Autors (bestanden, Sammlung auf Französisch)**

| Messung | Vor der Reparatur | Nach der Reparatur |
|---|---|---|
| Fenster „Fehlende Dateien“ beim Öffnen | ja | — |
| `verifier_collection.py` | Code 1: „Fond du cours“ (Kurshintergrund) nicht gefunden; „Capture de la démonstration“ (Aufnahme der Vorführung) mit `window = 0` | — |
| Mittlere Luminanz des Renderings von „Kurs“ (0 bis 255) | 2,3 | 238,8 |
| Stimme stummgeschaltet | ja | nein |
| Spitzenpegel der Stimme | +18 dBFS (Stummschaltung aufgehoben, Verstärkung vorhanden) | −6 dBFS |
| Synchronisationsausgleich der Stimme | 400 ms | 0 ms |
| Mittlere Abweichung zum Rendering der Lösung (0 = identisch) | — | 3,79 |

Die verbleibende Abweichung kommt vom aufgenommenen Fenster, das nicht dasselbe ist wie in der Lösung.

Ein erster Durchgang des Tests, nur mit den ersten vier Fehlern, ergab ähnliche Werte: Luminanz 2,3, dann 238,9; Spitzenpegel −6 dBFS nach der Reparatur; Abweichung 3,96. Der fünfte Fehler wurde danach hinzugefügt, damit die Übung auch die Synchronisation prüft.

---

## Übung 15.2 – Sichern und wiederherstellen

**Test des Autors (bestanden)**: Die Dateien der Sammlung „Pas à pas — Émission“ (deutsch: „Schritt für Schritt — Sendung“) und des Profils des Buchs wurden in einen Testordner kopiert, was einem Export entspricht. Die Kopie der Sammlung wurde anschließend unter einem anderen Namen neu geladen. Die Menüs „Exportieren“ und „Importieren“ wurden nicht ferngesteuert: Ihre Dialogfenster sind die des Systems.

| Kontrolle | Ergebnis |
|---|---|
| Szenen | dieselben 10 Szenen, in derselben Reihenfolge |
| Quellen | dieselben 17 Quellen |
| Dateien des exportierten Profils | `basic.ini`, `recordEncoder.json` |
| Sensible Felder im exportierten Profil | 0 (in diesem Profil ist kein Streaming-Dienst eingerichtet) |
| `verifier_collection.py` | Code 0; absolute Pfade gemeldet, unter `/Users/Shared`, alle vorhanden |

**Was der Export nicht enthält:** die Medien selbst (nur ihre Pfade), die Plugins, die integrierten Skripte und das Passwort des WebSocket-Servers. Ein Profil, das einen Streamschlüssel enthält (`service.json`), wird nie weitergegeben.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Fenster „Fehlende Dateien“ nach dem Import auf einem anderen Computer | Medien an einem anderen Ort | „Ordner durchsuchen …“ oder `verifier_collection.py --corriger` |
| Ausgabeeinstellungen verloren | Profil nicht exportiert | Exportieren Sie auch das Profil |
| Quellen anders angeordnet | Sammlung für eine andere Auflösung erstellt | Szenensammlung › Basisauflösung anwenden (Abschnitt 15.7) |
