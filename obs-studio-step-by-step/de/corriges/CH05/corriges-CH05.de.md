# Kapitel 5 – Lösungen

Lösungen der Übungen 5.1 und 5.2 („Bildschirm, Fenster, Anwendungen und Medien aufnehmen“). Lizenz CC BY 4.0.

---

## Übung 5.1 – Die unsichtbare Mitteilung

**Was Sie feststellen sollten:** Das Banner erscheint auf Ihrem Bildschirm, über dem Demofenster; im Video bleibt das Fenster unversehrt. Mit der Methode „Monitoraufnahme“ erscheint das Banner im Video: Löschen Sie diese zweite Datei.

**Warum:** Die Fensteraufnahme erhält nur das Bild des gewählten Fensters, selbst wenn ein anderes davor liegt.

**Anmerkung des Autors:** Der Test für das Buch zeigte während der Mitteilung eine unveränderte Fensteraufnahme, konnte aber ohne Foto des Bildschirms nicht prüfen, ob das Banner tatsächlich sichtbar war. Ihr eigener Test bestätigt es.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Es erscheint keine Mitteilung | Fokus aktiv oder Mitteilungen des Terminals abgelehnt | Systemeinstellungen › Mitteilungen; oder eine Testerinnerung |
| Die Mitteilung ist im Video | Methode „Monitoraufnahme“ | Methode „Fensteraufnahme“ |

---

## Übung 5.2 – Ein Titel, der sich von selbst ändert

**Einstellungen:** Quelle Text (FreeType 2), Texteingabe: Aus Datei; Textdatei: Ihre Kopie von `titre.de.txt`.

**Was Sie feststellen sollten:** Einige Sekunden nach dem Speichern der Datei ändert sich der Titel in der Vorschau. Test des Autors: weniger als 3 Sekunden.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Der Titel ändert sich nicht | Sie bearbeiten eine andere Datei als die gewählte | Prüfen Sie den Pfad in den Eigenschaften |
| Umlaute und Sonderzeichen unlesbar | Datei in einer anderen Kodierung gespeichert | Speichern Sie sie in UTF-8 |
