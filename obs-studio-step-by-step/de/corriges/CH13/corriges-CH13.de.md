# Kapitel 13 – Lösungen

Lösungen der Übungen 13.1 und 13.2 und der Projekte 6 und 7 („Virtuelle Kamera und Präsentationsstudio“). Lizenz CC BY 4.0. Messungen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Es wurden weder eine echte Kamera noch ein Mikrofon noch eine Videokonferenz-Anwendung geöffnet: Der „Client“ der virtuellen Kamera war OBS selbst.

Abweichungen: mittlerer Unterschied zwischen zwei Bildern, von 0 (identisch) bis 255 (Schwarz gegen Weiß), gemessen an Renderings in 1280 × 720.

---

## Projekt 6 – Ein virtuelles Studio ohne echten Greenscreen

**Lösung:** die Sammlung `collections/de/ch13-projets-06-07-studio.json`. Sie enthält „Bühne“, „Studio-Einblendungen“, die Einstellungen Totale, Nahaufnahme und Folie sowie „Rückkanal virtuelle Kamera“. Wählen Sie in „Rückkanal“ das Gerät „OBS Virtual Camera“: In der Lösung ist es leer gelassen.

**Die Rechnung für die Nahaufnahme.** Die Moderatorin steht rechts auf der Bühne. Man behält x von 1030 bis 1920 und y von 180 bis 680:

- Zuschnitt: 1030 links, 1920 − 1920 = **0** rechts, **180** oben, 1080 − 680 = **400** unten;
- behaltener Bereich: 890 × 500; 890 ÷ 500 = 1,78, das Format 16:9: kein schwarzer Balken;
- Vergrößerung: 1920 ÷ 890 = **2,16**, unter der Grenze von 2,5.

**Kontrolle des Autors:** Sammlung in OBS neu geladen, in den fünf Sprachen des Begleitmaterials. Kein Medium fehlt. Moderatorin wird abgespielt. Abweichung zu den Renderings im Kapitel: 0,6 bis 1,2 bei der Totalen, 0,3 bis 0,9 bei der Nahaufnahme. Die Texte der Bauchbinde ändern sich je nach Sprache.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Moderatorin vor dem Pult | Reihenfolge der Quellen | „Pult“ in der Liste über die Moderatorin |
| Schwarze Balken in der Nahaufnahme | Zugeschnittener Bereich nicht im Format 16:9 | Neu rechnen: Breite ÷ Höhe = 1,78 |
| Grüner Saum um die Moderatorin | Chroma Key zu schwach | Erhöhen Sie die Ähnlichkeit in kleinen Schritten (Kapitel 9) |
| Moderatorin fehlt in einer gesendeten Einstellung | Typ „Szene“ und Video auf Standardeinstellung | Entfernen Sie das Häkchen bei „Wiedergabe bei Quellenaktivierung erneut starten“, starten Sie OBS neu |

---

## Projekt 7 – Ein Webinar mit der virtuellen Kamera moderieren

**Messungen des Autors** (Schritt 4, Rückkanal in OBS):

| Messung | Wert |
|---|---|
| Empfangenes Bild verglichen mit der gesendeten Szene | Abweichung 0,32 |
| Dasselbe, verglichen mit dem gespiegelten Bild | Abweichung 72,4: Das empfangene Bild ist seitenrichtig |
| Empfangenes Bild verglichen mit Schwarz | Abweichung 95,1: Das Bild ist nicht leer |
| Nachführung einer Änderung in der Szene | 0,1 s |
| Audioeingang „OBS“ im System angelegt | nein |
| Prozessorlast von OBS, ohne virtuelle Kamera / mit / mit einem Client | 4,39 % / 4,18 % / 4,11 % |

Schritt 3 (Photo Booth, FaceTime, Kamera, Cheese) wurde **nicht durchgeführt**: Er hätte die Kamera des Mac eingeschaltet. Die eigene Spiegelung der Vorschau in jeder Anwendung wurde daher nicht beobachtet.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| „OBS Virtual Camera“ fehlt in der Anwendung | Erweiterung nicht erlaubt (macOS) oder Anwendung vor dem Start geöffnet | Systemeinstellungen; starten Sie die Anwendung neu |
| Bild eingefroren, Konturen doppelt | Typ „Programm“ und Rückkanal im Programm | Typ „Szene“ oder Rückkanal in einem Projektor |
| Text nur bei Ihnen spiegelverkehrt | Spiegelung der Vorschau in der Anwendung | Normal: Die anderen Teilnehmenden lesen ihn seitenrichtig |
| Kein Ton bei den Teilnehmenden | Die virtuelle Kamera überträgt nur das Bild | Wählen Sie das Mikrofon in der Anwendung |

---

## Übung 13.1 – Während der Sitzung die Einstellung wechseln

**Einstellungen:** Typ „Programm“; „Rückkanal virtuelle Kamera“ in einem Projektor: Rechtsklick auf die Quelle › „Quellenprojektor öffnen“ › „Fenstermodus“; Übergang Überblende von 300 ms.

| Messung | Wert |
|---|---|
| Projektor verglichen mit dem Programm | Abweichung 0,46 |
| Nachführung eines Einstellungswechsels, Übergang eingeschlossen | 0,42 bis 0,53 s (4 Wechsel) |
| Abweichung nach dem Wechsel | 0,48 bis 1,39 |
| Bewegt sich die Moderatorin im Rückkanal? | ja, das Bild ändert sich in weniger als 1 s |

**Die Falle, überprüft:** Derselbe Rückkanal, **ins Programm** gesetzt, mit dem Typ „Programm“, ergibt ein eingefrorenes Bild mit doppelten, farbigen Konturen. Das gesendete Bild wird an sich selbst zurückgesendet. Der Projektor vermeidet die Schleife, weil er nicht ins Programm eingeht.

---

## Übung 13.2 – Eine dritte Einstellung, ohne neue Quelle

**Die Rechnung.** Der Rahmen der Folie misst 872 × 490 und liegt bei 134, 164, auf einer Leinwand von 1920 × 1080:

- links: **134**;
- rechts: 1920 − (134 + 872) = **914**;
- oben: **164**;
- unten: 1080 − (164 + 490) = **426**;
- behaltener Bereich: 872 × 490; 872 ÷ 490 = 1,78, das Format 16:9;
- Vergrößerung: 1920 ÷ 872 = **2,2**.

In „Studio — Folie“: die Szene „Bühne“ allein, ohne „Studio-Einblendungen“; Transformation: „Anpassen“, 1920 × 1080, dann der obige Zuschnitt.

**Kontrolle des Autors:** Rendering verglichen mit der Folie allein, Abweichung 0,67; verglichen mit der Totalen 132,9. Die Einstellung zeigt weder die Moderatorin noch die Kulisse.

**Die Folie wechseln** (diapo-1 → diapo-2, in „Bühne“):

| Einstellung | Ändert sie sich? | Messung |
|---|---|---|
| Studio — Totale | ja, im Bildschirm der Kulisse | 1,47 % der Pixel des Bildschirms geändert |
| Studio — Folie | ja | 1,45 % der Pixel geändert |
| Studio — Nahaufnahme | **nein** | 0 % außerhalb der Moderatorin: Die Einstellung beginnt bei x = 1030, der Bildschirm endet bei x = 1006 |

Die beiden Folien haben denselben Hintergrund: Nur die Ziffer, die Farbe und die Markierungen ändern sich, daher diese kleinen Prozentsätze.
