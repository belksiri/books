# Aufbau des Begleitmaterials

Dieses Dokument erklärt, wo jede Ressource liegt und warum. Für den Einstieg lesen Sie besser `demarrage/GUIDE-DEBUTANT.de.md`.

## Grundsätze

1. **Eine Ressource, ein einziger Ort.** Die Medien liegen nach Kapiteln geordnet in `medias/CHnn/`, nur einmal, auch wenn mehrere Projekte sie verwenden. Die Sammlungen verweisen auf sie.
2. **Gemeinsames und Lokalisiertes getrennt.** Die Medien, die Skripte und die Einstellungen sind für die fünf Sprachen gemeinsam. Was in OBS zu lesen ist (Namen der Szenen, Quellen und Profile, angezeigte Texte), gibt es in jeder Sprache: `collections/<Sprache>/`, `profils/<Sprache>/`. Die Leitfäden waren zunächst nur auf Französisch (Suffix `.fr.md`); die deutschen Fassungen tragen das Suffix `.de.md`. Einige Dokumente gibt es bisher nur auf Französisch.
3. **Nichts Persönliches.** Keine Datei enthält einen rechnerspezifischen Pfad, ein Passwort oder einen echten Streamschlüssel. Die Pfade der Medien werden auf Ihrem Computer aufgelöst, durch `installer_ressources.py` oder durch OBS selbst.
4. **Befehle und Bezeichner werden nicht übersetzt.** Dateinamen, Optionen der Skripte, Schlüssel der Einstellungen und Bezeichner der Quelltypen sind in allen Sprachen gleich.

## Verzeichnisstruktur

```text
obs-studio-pas-a-pas-compagnon/
├── README.md, LISEZMOI.md        point d'entrée (plusieurs langues), mode d'emploi (français)
├── LICENCES.md, LICENSES/        licences de chaque dossier et leurs textes complets
├── SHA256SUMS.txt                empreinte de chaque fichier
├── demarrage/                    guide du débutant
├── collections/<langue>/         12 collections de scènes (fr, en, de, es, nl)
├── profils/<langue>/             9 profils (dossiers à importer tels quels)
├── medias/CHnn/                  médias par chapitre, avec leur manifeste
├── exercices/                    tableau des exercices : ressources, critère, corrigé, validation
├── corriges/CHnn/                corrigés par chapitre
├── projets/                      une fiche par projet
├── scripts/                      préparation, vérificateurs, mesure, fenêtres de démonstration
├── automatisation/               WebSocket : client, exemples, projet 9 et ses tests, conducteur
├── scripts-obs/                  script intégré à OBS (Lua et Python)
├── serveur/                      configuration et mode d'emploi du serveur local
├── fiches/                       fiches à imprimer et mémento
├── mises-a-jour/                 changements d'OBS après la 33.0.3, errata
├── documentation/                ce document, compatibilité, profils, médias, manifeste
└── modeles/, chaines/            sources de régénération des collections et des profils
```

Die Kommentare dieser Übersicht sind auf Französisch. Von oben nach unten: Einstieg (mehrere Sprachen) und Anleitung (französisch; deutsch: `LIESMICH.md`); Lizenzen jedes Ordners und ihre vollständigen Texte (deutsche Übersicht: `LIZENZEN.md`); Prüfsumme jeder Datei; Einsteigerleitfaden; 12 Szenensammlungen; 9 Profile (Ordner, die unverändert importiert werden); Medien nach Kapiteln, mit ihrem Manifest; Tabelle der Übungen (Ressourcen, Kriterium, Lösung, Validierung); Lösungen nach Kapiteln; ein Blatt pro Projekt; Vorbereitung, Prüfskripte, Messung, Demofenster; WebSocket (Client, Beispiele, Projekt 9 und seine Tests, Ablaufplan); in OBS integriertes Skript (Lua und Python); Konfiguration und Anleitung des lokalen Servers; Blätter zum Ausdrucken und Kurzreferenz; Änderungen von OBS nach 33.0.3, Errata; dieses Dokument, Kompatibilität, Profile, Medien, Manifest; Quellen zum Neuerzeugen der Sammlungen und Profile.

## Die Dateinamen

| Ressource | Konvention | Beispiel |
|---|---|---|
| Sammlung | `chNN-<projet ou exercice>-<sujet>.json`, nach Sprache abgelegt | `collections/de/ch09-projet-04-composer.json` |
| Sammlung eines eigenständigen Projekts | gleicher Name, Sprache als Suffix | `ch09-projet-04-composer.de.json` |
| Name der Sammlung in OBS | Präfix der Sprache, Geviertstrich, Thema | „Schritt für Schritt — Komponieren“, „Pas à pas — Composer“, „Step by Step — Compose“ |
| Profil | `PAP_<usage>_<définition et cadence>_<encodeur>` | `PAP_Tutoriel_1080p30_x264` |
| Name des Profils in OBS | Präfix der Sprache, Verwendung, Encoder | „Schritt für Schritt — Tutorial 1080p30 (x264)“ |
| Medium | Thema, Dauer oder Auflösung, Sprache, wenn es Text enthält | `demo-ch08-1080p60-20s.mp4`, `image-cible-prj04.fr.png` |
| Leitfaden | Thema, Sprache | `GUIDE-DEBUTANT.de.md` |

Die Bestandteile der Dateinamen (`projet`, `sujet`, `usage` …) sind französisch und werden nicht übersetzt. Das Präfix der Sprache („Schritt für Schritt“, „Pas à pas“ …) macht jeden Namen in OBS eindeutig: Die Sammlungen des Buchs lassen sich nicht mit Ihren eigenen verwechseln.

## Drei Wege, eine Sammlung zu importieren

| Methode | Python | Was passiert | Wann verwenden |
|---|---|---|---|
| A. `installer_ressources.py` | ja | Das Skript ersetzt das Token `@@MEDIAS@@` durch den Pfad des Ordners `medias` auf Ihrem Computer, in einer Kopie, die nach `a-importer/` geschrieben wird | Vollständiges Begleitmaterial, mehrere Sammlungen |
| B. Ordner eines Projekts | nein | Die Pfade beginnen mit `./medias/`; der Importer von OBS ordnet sie dem Ordner der importierten Datei zu | Ein einzelnes Projekt |
| C. Fehlende Dateien | nein | OBS meldet die nicht gefundenen Medien; „Ordner durchsuchen …“ findet sie anhand ihres Namens | Vollständiges Begleitmaterial, ohne Python |

## Das vollständige Begleitmaterial und die eigenständigen Projekte

Jedes Archiv `obs-studio-pas-a-pas-projet-NN.zip` (französische Ausgabe) enthält **eine Kopie** der Medien, der Werkzeuge, der Lösung und der Profile seines Projekts: Es funktioniert allein, ohne das vollständige Begleitmaterial. Die Medien sind insgesamt also zweimal vorhanden (im vollständigen Begleitmaterial und im Archiv des Projekts): Das ist gewollt, damit man nur herunterlädt, was man braucht. Innerhalb desselben Archivs ist keine Datei doppelt vorhanden, außer in Ausnahmen, die `documentation/MANIFESTE.csv` meldet.

**Die deutsche Ausgabe** (`obs-studio-schritt-fuer-schritt-begleitmaterial-de.zip`) hat denselben Aufbau, nur mit den deutschen Dateien: `LIESMICH.md`, `LIZENZEN.md`, `collections/de/`, `profils/de/`, die Anleitungen `.de.md` und die erzeugten Blätter (`projets/projet-NN.de.md`, `exercices/EXERCICES.de.md`, `documentation/PROFILS.de.md`, `documentation/MEDIAS.de.md`). Die deutschen Fassungen der Programme liegen in `automatisation/de/`, `corriges/CH14/de/` und `scripts-obs/de/`. Die Medien kommen getrennt, in `obs-studio-pas-a-pas-medias-communs.zip`, für alle Sprachen gemeinsam: Entpacken Sie es in den Ordner des Begleitmaterials. Die Projektarchive der deutschen Ausgabe (`obs-studio-schritt-fuer-schritt-projekt-NN-de.zip`) enthalten keine Medien: Entpacken Sie das gemeinsame Medienarchiv in den Ordner des Projekts.

## Woher die Dateien stammen

Die Sammlungen werden aus `modeles/*.modele.json` (Struktur) und `chaines/*.json` (Texte jeder Sprache) durch `scripts/generer_collections.py` erzeugt; die Profile aus `modeles/profils.json` durch `scripts/generer_profils.py`. Der Katalog `modeles/catalogue.json` verbindet jede Sammlung mit ihrem Kapitel, ihrem Projekt und den Einstellungen, die nach dem Import vorzunehmen sind. Um das Buch durchzuarbeiten, brauchen Sie diese Werkzeuge nicht.
