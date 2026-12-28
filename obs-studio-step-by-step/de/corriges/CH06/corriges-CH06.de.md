# Kapitel 6 – Lösungen

Lösungen der Übungen 6.1 und 6.2 („Der Ton: Quellen, Pegel, Monitoring und Spuren“). Lizenz CC BY 4.0.

Die genannten Zahlen wurden auf dem Computer des Autors gemessen: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Übung 6.1 – Eine zu laute Stimme

**Erwartete Einstellung:** Regler auf etwa −10 dB. Messung des Autors: Spitzenpegel +1,1 dBFS mit dem Regler auf 0 dB; −8,8 dBFS mit dem Regler auf −10 dB.

```bash
python3 mesurer_niveaux.py VOTRE-FICHIER.mov --crete-max -6 --langue de
```

Das Skript zeigt „BESTANDEN“ an, wenn der Spitzenpegel unter −6 dBFS bleibt.

**Warum das Knistern hörbar bleibt:** Die Datei `voix-trop-forte-30s.wav` ist bereits in ihrer Wellenform übersteuert; der Regler senkt den gesamten Ton, die Verzerrung eingeschlossen. Bei einem echten Mikrofon senken Sie seine Verstärkung vor OBS.

---

## Übung 6.2 – Einen Versatz messen und korrigieren

**Erwartete Messung:** Ton um etwa 200 ms verspätet (die Datei `clap-son-200ms.wav` ist um 200 ms versetzt; OBS fügt beim Start der beiden Medien eine schwankende Abweichung hinzu: Der Autor hat 186 bis 265 ms gemessen).

**Korrektur:** Der Ton ist verspätet, also Filter „Videoverzögerung (Asynchron)“ auf dem Video der Klappe, mit dem gemessenen Wert.

```bash
python3 mesurer_decalage.py AVANT.mov --langue de
python3 mesurer_decalage.py APRES.mov --langue de
```

**Ergebnis des Autors, drei Versuche:** nach der Korrektur −2, −14 und −22 ms, unter den 33 ms eines Einzelbilds.

| Befund | Wahrscheinliche Ursache | Korrektur |
|---|---|---|
| Die Messung ändert sich nach der Korrektur nicht | Synchronisationsausgleich statt des Filters eingestellt (Ton verspätet) | Verspäteter Ton wird korrigiert, indem man das Bild verzögert |
| Der Versatz hat seinen Wert geändert | Zwischen den beiden Messungen Szene gewechselt oder Medien neu gestartet | Messen Sie erneut und korrigieren Sie, ohne die Szene zu wechseln |
| Das Skript findet keinen Blitz | Video der Klappe ausgeblendet oder zu klein | Video sichtbar und groß |
