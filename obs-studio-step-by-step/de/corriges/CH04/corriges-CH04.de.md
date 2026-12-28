# Kapitel 4 – Lösungen

Lösungen der Übungen 4.1 und 4.2 und des Projekts 2 („Szenen und Quellen: ein Layout aufbauen“). Lizenz CC BY 4.0.

Die genannten Zahlen wurden auf dem Computer des Autors erhoben: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Projekt 2 – Eine Präsentation in vier Szenen

**Erwarteter Zustand:** fünf Szenen, in dieser Reihenfolge: Begrüßung, Bildschirm, Bildschirm mit Sprecher, Ende, Gestaltung.

| Szene | Elemente, vom Vordergrund zum Hintergrund |
|---|---|
| Gestaltung | Logo (auf ein Drittel verkleinert, oben rechts) |
| Begrüßung | Titel „Donnerstags-Workshop“; Logo (Verweis, links); Hintergrund Begrüßung (Sperren empfohlen) |
| Bildschirm | Gestaltung (verschachtelte Szene, gesperrt); Demo-Aufnahme (ganze Leinwand); Hintergrundfarbe |
| Bildschirm mit Sprecher | Gestaltung (gesperrt); Bauchbinde (Gruppe: Name, Sprecher); Demo-Aufnahme (Verweis, verkleinert); Hintergrundfarbe (Verweis) |
| Ende | Logo (Verweis, zentriert); Danke; Hintergrund Ende |

Sprecher: Position X 1420, Y 252; Zuschnitt 340 px links und rechts; Ton stummgeschaltet.

**Prüfung:** Klicken Sie auf jede Szene und vergleichen Sie sie mit Abbildung 4.11 im Buch. Verschieben Sie das Logo in Gestaltung: Es muss sich in Bildschirm und in Bildschirm mit Sprecher bewegen, nicht in Begrüßung und nicht in Ende (das sind Verweise auf dieselbe Quelle, aber andere Elemente).

**Die mitgelieferte Sammlung** (`collections/de/ch04-projet-02-construire.json`) enthält Pfade, die noch zu vervollständigen sind. Bereiten Sie sie im Ordner des Begleitmaterials vor:

```bash
python3 scripts/generer_collections.py GROUPE-B PRJ-02 --langues de --medias "$PWD/medias" --sortie a-importer
```

Dann Menü Szenensammlung › Importieren, wählen Sie die erzeugte Datei `a-importer/PRJ-02.json`, öffnen Sie die Eigenschaften von „Demo-Aufnahme“ und wählen Sie das Demofenster. Ohne diesen Schritt zeigen die beiden Bildschirmszenen ein leeres Bild.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Das Logo bewegt sich nur in einer Szene | Logo zweimal hinzugefügt statt über Gestaltung | Ersetzen Sie es durch die Szene Gestaltung |
| Fehlende Medien beim Import | Medienordner verschoben | Wählen Sie jede Datei neu aus oder installieren Sie die Ressourcen neu |
| Leerer Bildschirm | Demofenster nicht gewählt oder geschlossen | Öffnen Sie es und wählen Sie es neu aus |

---

## Übung 4.1 – Ein Zielbild nachbauen

**Genaue Werte** (Datei `medias/CH04/image-cible.fr.json`, Leinwand 1920 × 1080):

| Element | Position (X, Y) | Skalierung | Zuschnitt |
|---|---|---|---|
| Hintergrund Ende | 0, 0 | 1 | — |
| Folie (`diapo-2.png`) | 60, 60 | 0,6 | — |
| Sprecher | 1290, 60 | 0,95 | 340 px links und rechts |
| Logo | 60, 800 | 0,4 | — |
| Text „Ihr Name“ | 1290, 780 | 1 | — |

**Prüfung:** Öffnen Sie `image-cible.fr.png` neben Ihrer Vorschau; jede Kante muss auf dieselbe Linie des Rasters fallen, auf weniger als 20 px genau. Das Transformationsfenster zeigt die Werte Ihres Elements: Vergleichen Sie sie mit der Tabelle.

---

## Übung 4.2 – Von der Kopie zum Verweis

**Was Sie feststellen sollten:** Nach der Änderung der ursprünglichen Quelle zeigt das als Verweis eingefügte Element den neuen Text; die doppelte Kopie („Danke 2“) behält den alten: Sie ist eine andere Quelle.

**Erwarteter Endzustand:** Löschen Sie „Danke 2“ (Papierkorb im Dock Quellen) und fügen Sie dann erneut als Verweis ein: eine einzige Quelle „Danke“, sichtbar in Ende und in Begrüßung. Im Menü Quelle hinzufügen › Text darf die Liste der vorhandenen Quellen „Danke 2“ nicht mehr anzeigen.
