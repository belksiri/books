# Kapitel 9 – Lösungen

Lösungen der Übung 9.1 und des Projekts 4 („Kompositionen: Videofilter, Masken und Keying“). Lizenz CC BY 4.0.

Die genannten Zahlen wurden auf dem Computer des Autors gemessen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, mit den Medien aus dem Begleitmaterial (synthetische Zeichnungen, keine echte Kamera).

---

## Übung 9.1 – Die Farben wiederherstellen

**Erwartete Einstellungen** (Filter „Farbkorrektur“ auf dem flauen Video):

| Einstellung | Wert | Warum |
|---|---|---|
| Kontrast | 0,60 | Beim flauen Video ist der Kontrast auf 80 % reduziert |
| Sättigung | 0,50 | Seine Sättigung ist auf 55 % reduziert |
| Helligkeit | 0,02 | Es wurde um 0,05 abgedunkelt; der Kontrast gleicht den Rest aus |
| Farbe multiplizieren | `#fff4ff` | Senkt das Grün leicht, um den blaugrünen Farbstich auszugleichen |
| Gamma, Farbtonverschiebung, Deckkraft | Standard | — |

**Messungen des Autors** (`comparer_images.py`, Toleranz 6 % pro Bildviertel):

| Bild | Am stärksten abweichendes Viertel | Urteil |
|---|---|---|
| Flaues Video, ohne Filter | 94,9 % | À REVOIR (zu überarbeiten) |
| Mit den obigen Einstellungen | 5,8 % | CONFORME (konform) |

Das Ergebnis liegt knapp unter der Toleranz: Kleine Abweichungen in den Einstellungen genügen, um darüber zu kommen. Justieren Sie in kleinen Schritten (0,05) und achten Sie dabei auf Wange und Hemd. Diese Einstellungen sind die besten von 81 ausprobierten Kombinationen (mittlere RGB-Abweichung 53 → 13,8 über drei Bereiche).

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Bild grünstichig | Multiplikation zu stark | Zurück zu `#ffffff`, dann nur einen Kanal senken |
| Immer noch flau | Sättigung oder Kontrast auf 0 | Erhöhen Sie sie |
| „PRÜFEN“ in nur einem Viertel | Ein schlecht korrigierter Bereich (Hintergrund oder Hemd) | Vergleichen Sie das Differenzbild (`--ecarts ecarts.png`) |

---

## Projekt 4 – Ein Lehrvideo gestalten

**Lösung:** die Sammlung `collections/de/ch09-projet-04-composer.json`, vorzubereiten mit `installer_ressources.py --langue de` (siehe LIESMICH). Sie enthält:

| Szene | Elemente, von unten nach oben | Filter |
|---|---|---|
| Bauchbinde | Bauchbinde Hintergrund, Name („Léa“), Funktion („Trainerin“) | — |
| Kursgestaltung | Kurstitel, Bauchbinde (Szene, Zeige-Übergang: Überblende 300 ms) | — |
| Kurs — runde Webcam | Kurshintergrund, Webcam (zugeschnitten 280 px links und rechts, × 0,667), Runder Rahmen, Kursgestaltung | Webcam: Farbkorrektur; LUT anwenden (lut-chaude.cube, 0,5); Bildmaske/-vermischung (masque-rond.png, Alphakanal) |
| Kurs — Greenscreen | Kurshintergrund (Verweis), Sprecher (Greenscreen), auf jeder Seite 300 px zugeschnitten, Kursgestaltung | Sprecher: Chroma Key (Grün, Standardeinstellungen); LUT anwenden (0,5) |

**Messungen des Autors:** Aufnahme der Ausgabe verglichen mit `image-cible-prj04.fr.png`: 0 % in jedem Viertel, CONFORME (bestanden). Gegenprobe ohne Farbkorrektur: 20,1 % in einem Viertel, À REVOIR (prüfen); französische Meldungen des Skripts zum Zeitpunkt des Tests. Sammlung in OBS neu geladen: Rendering 0,6 %, CONFORME.

**Grenze:** Ohne die Maske antwortet das Prüfskript trotzdem „BESTANDEN“, weil die Ecken des Videos hellgrau auf hellgrauem Hintergrund sind. Prüfen Sie die runde Form mit bloßem Auge.
