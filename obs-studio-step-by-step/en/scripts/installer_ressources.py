#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Prépare les collections et les profils du compagnon à importer dans OBS Studio — OBS Studio, pas à pas.

Ce script NE MODIFIE PAS votre configuration d'OBS. Il crée un dossier « a-importer » contenant :
  - les collections de scènes, dans votre langue, qui pointent vers les médias de CE dossier compagnon ;
  - les profils adaptés à votre système (avec, si vous le demandez, votre dossier d'enregistrement).
Vous les importez ensuite vous-même dans OBS :
  - Collection de scènes › Importer... › Parcourir... : choisissez un fichier .json de « a-importer/collections » ;
  - Profil › Importer... : choisissez un dossier de « a-importer/profils ».
Ne déplacez plus le dossier compagnon ensuite : les collections pointent vers lui. Sinon, relancez le script.

Prérequis : Python 3.9 ou plus récent. Aucune bibliothèque à installer.
Usage :
  python3 installer_ressources.py [--langue fr] [--collections ID ...] [--enregistrements DOSSIER] [--sortie DOSSIER]
    --langue           fr (défaut), en, de, es, nl : noms des scènes, des sources et des profils ;
                       messages en anglais avec en, en allemand avec de, en français sinon
    --collections      identifiants à préparer (défaut : toutes) ; --liste les affiche
    --enregistrements  dossier où OBS rangera les vidéos (défaut : celui d'OBS, Vidéos ou Movies)
    --sortie           où créer « a-importer » (défaut : à la racine du compagnon)
Code de retour : 0 si tout est prêt ; 1 si un média manque.
"""
from __future__ import annotations

import argparse, json, platform, shutil, sys
from pathlib import Path

COMPAGNON = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from generer_profils import charger as charger_profils, fichiers_profil  # noqa: E402

LANGUES = ["fr", "en", "de", "es", "nl"]

# Messages affichés, par langue (en et de ; es et nl gardent les messages français, sans changement).
MESSAGES = {
    "fr": {"description": "Prépare les collections et les profils du compagnon (dossier « a-importer »).",
           "aide_langue": "langue des collections, des profils et des messages (défaut : fr)",
           "aide_liste": "affiche les collections disponibles et s'arrête",
           "ligne_liste": "{:22} chapitre {:>2}  {}", "inconnus": "Identifiants inconnus : {} (voir --liste)",
           "dossier": "Dossier préparé : {}", "collection": "  Collection « {} » : collections/{}.json",
           "apres": "      après l'import : {}", "profil": "  Profil « {} » : profils/{}  ({})",
           "videos": "  Vidéos enregistrées dans : ", "defaut": "le dossier par défaut d'OBS (Vidéos ou Movies)",
           "absents": "Médias absents : ",
           "wav": "Les fichiers .wav se recréent avec les scripts generer_medias_*.py (voir LISEZMOI). Relancez ensuite ce script.",
           "fin": "Dans OBS : Collection de scènes › Importer... (bouton « Parcourir... »), puis Profil › Importer..."},
    "en": {"description": "Prepares the companion collections and profiles (“a-importer” folder).",
           "aide_langue": "language of the collections, the profiles and the messages (default: fr)",
           "aide_liste": "lists the available collections and stops",
           "ligne_liste": "{:22} chapter {:>2}  {}", "inconnus": "Unknown identifiers: {} (see --liste)",
           "dossier": "Folder prepared: {}", "collection": "  Collection “{}”: collections/{}.json",
           "apres": "      after importing: {}", "profil": "  Profile “{}”: profils/{}  ({})",
           "videos": "  Videos recorded to: ", "defaut": "the default OBS folder (Videos or Movies)",
           "absents": "Missing media: ",
           "wav": "The .wav files are recreated with the generer_medias_*.py scripts (see README.md). Then run this script again.",
           "fin": "In OBS: Scene Collection › Import... (“Browse” button), then Profile › Import..."},
    "de": {"description": "Bereitet die Sammlungen und Profile des Begleitmaterials vor (Ordner „a-importer“).",
           "aide_langue": "Sprache der Sammlungen, der Profile und der Meldungen (Standard: fr)",
           "aide_liste": "zeigt die verfügbaren Sammlungen an und beendet sich",
           "ligne_liste": "{:22} Kapitel {:>2}  {}", "inconnus": "Unbekannte Kennungen: {} (siehe --liste)",
           "dossier": "Vorbereiteter Ordner: {}", "collection": "  Sammlung „{}“: collections/{}.json",
           "apres": "      nach dem Import: {}", "profil": "  Profil „{}“: profils/{}  ({})",
           "videos": "  Aufnahmen gespeichert in: ", "defaut": "dem Standardordner von OBS (Videos oder Filme)",
           "absents": "Fehlende Medien: ",
           "wav": "Die .wav-Dateien werden mit den Skripten generer_medias_*.py neu erzeugt (siehe LISEZMOI.md). "
                  "Starten Sie dieses Skript danach erneut.",
           "fin": "In OBS: Szenensammlung › Importieren... (Schaltfläche „Durchsuchen“), dann Profil › Importieren..."},
}

# Textes du catalogue (modeles/catalogue.json, modeles/profils.json) en anglais et en allemand. Le catalogue reste
# la référence en français ; un texte absent ici est affiché en français. Les noms de sources cités sont ceux des
# chaînes de la langue (compagnon/chaines/*.<langue>.json) ; « macOS Screen Capture » et « Missing Files » sont les
# libellés d'OBS 33.0.3 (clés mac-capture:SCK.Name et MissingFiles).
CATALOGUE = {
    "en": {
        "usage": {
            "CH03-Demo": "Project 1 and exercises 3.1 to 3.3",
            "PRJ-02": "Project 2 (answer key); starting point for exercises 4.1, 4.2, 5.1 and 5.2",
            "CH08-Demo": "Project 5 and exercises 8.1 to 8.3", "PRJ-04": "Project 4 (answer key)",
            "EXR-CH10-001": "Exercises 10.1 and 10.2", "PRJ-03": "Project 3 (answer key) and exercise 11.1",
            "PRJ-08": "Project 8 and exercise 12.1", "PRJ-06": "Projects 6 and 7, exercises 13.1 and 13.2",
            "PRJ-09": "Project 9 and exercise 14.2",
            "EXR-CH15-001": "Exercise 15.1: deliberately faulty collection (five faults)",
            "EXR-CH15-001-corrige": "Answer key for exercise 15.1", "PRJ-10": "Project 10 (answer key); exercise 15.2"},
        "apres_import": {
            "CH03-Demo": ["In “macOS Screen Capture”, choose the window of the demo page "
                          "(medias/CH03/demonstration.html open in your browser)."],
            "PRJ-02": ["In “Demo capture”, choose the window of the demo page."],
            "EXR-CH10-001": ["Assign the hotkeys of the five shots yourself (exercise 10.1): "
                             "a collection does not contain hotkeys."],
            "PRJ-03": ["Start the calculator first (python3 scripts/application_demonstration.py), "
                       "then choose its window in “Application capture”."],
            "PRJ-08": ["Start the clock (python3 scripts/horloge.py), then choose its window in “Clock”.",
                       "Set up the streaming service yourself (chapter 12), or import the “Local live” profile: "
                       "a collection never contains a key."],
            "PRJ-06": ["For Project 7: start the virtual camera, then choose “OBS Virtual Camera” "
                       "in the “Return” source."],
            "EXR-CH15-001": ["The “Missing Files” window that opens is part of the exercise. "
                             "For the capture, start the clock (python3 scripts/horloge.py)."],
            "EXR-CH15-001-corrige": ["Start the clock (python3 scripts/horloge.py), then choose its window "
                                     "in “Demo capture”."]},
        "objectif": {
            "PAP_Tutoriel_1080p30_x264": "Software demo, slideshow, calm screen capture",
            "PAP_Tutoriel_1080p30_Apple": "Same use, with the Mac's hardware encoder: spares the processor",
            "PAP_Mouvement_1080p60_Apple": "Fast motion (game, continuous scrolling): 60 frames per second",
            "PAP_Mouvement_1080p60_x264": "Fast motion without a hardware encoder; needs a powerful processor",
            "PAP_Pistes_separees_x264": "Project 5: mix, voice and music on three tracks",
            "PAP_Emission_4pistes_Apple": "Project 10: show recorded on four tracks (mix, presenter, guest, music)",
            "PAP_Emission_4pistes_x264": "Project 10 without a hardware encoder",
            "PAP_Direct_local_Apple": "Project 8: rehearsal of a live stream to the book's local server, "
                                      "4,000 kbit/s, Simple output mode",
            "PAP_Direct_local_x264": "Same rehearsal without a hardware encoder; Advanced output mode, "
                                     "to set a keyframe every 2 s"}},
    "de": {
        "usage": {
            "CH03-Demo": "Projekt 1 und Übungen 3.1 bis 3.3",
            "PRJ-02": "Projekt 2 (Lösung); Ausgangspunkt der Übungen 4.1, 4.2, 5.1 und 5.2",
            "CH08-Demo": "Projekt 5 und Übungen 8.1 bis 8.3", "PRJ-04": "Projekt 4 (Lösung)",
            "EXR-CH10-001": "Übungen 10.1 und 10.2", "PRJ-03": "Projekt 3 (Lösung) und Übung 11.1",
            "PRJ-08": "Projekt 8 und Übung 12.1", "PRJ-06": "Projekte 6 und 7, Übungen 13.1 und 13.2",
            "PRJ-09": "Projekt 9 und Übung 14.2",
            "EXR-CH15-001": "Übung 15.1: absichtlich fehlerhafte Sammlung (fünf Fehler)",
            "EXR-CH15-001-corrige": "Lösung zu Übung 15.1", "PRJ-10": "Projekt 10 (Lösung); Übung 15.2"},
        "apres_import": {
            "CH03-Demo": ["Wählen Sie in „macOS-Bildschirmaufnahme“ das Fenster der Vorführseite "
                          "(medias/CH03/demonstration.html, in Ihrem Browser geöffnet)."],
            "PRJ-02": ["Wählen Sie in „Demo-Aufnahme“ das Fenster der Vorführseite."],
            "EXR-CH10-001": ["Weisen Sie die Hotkeys der fünf Einstellungen selbst zu (Übung 10.1): "
                             "Eine Sammlung enthält keine Hotkeys."],
            "PRJ-03": ["Starten Sie zuerst den Rechner (python3 scripts/application_demonstration.py) "
                       "und wählen Sie dann sein Fenster in „Aufnahme der Anwendung“."],
            "PRJ-08": ["Starten Sie die Uhr (python3 scripts/horloge.py) und wählen Sie dann ihr Fenster in „Uhr“.",
                       "Richten Sie den Streamingdienst selbst ein (Kapitel 12) oder importieren Sie das Profil "
                       "„Lokaler Livestream“: Eine Sammlung enthält nie einen Schlüssel."],
            "PRJ-06": ["Für Projekt 7: Starten Sie die virtuelle Kamera und wählen Sie dann „OBS Virtual Camera“ "
                       "in der Quelle „Rückkanal“."],
            "EXR-CH15-001": ["Das Fenster „Fehlende Dateien“, das sich öffnet, gehört zur Übung. "
                             "Starten Sie für die Aufnahme die Uhr (python3 scripts/horloge.py)."],
            "EXR-CH15-001-corrige": ["Starten Sie die Uhr (python3 scripts/horloge.py) und wählen Sie dann "
                                     "ihr Fenster in „Aufnahme der Vorführung“."]},
        "objectif": {
            "PAP_Tutoriel_1080p30_x264": "Software-Vorführung, Diashow, ruhige Bildschirmaufnahme",
            "PAP_Tutoriel_1080p30_Apple": "Gleiche Verwendung mit dem Hardware-Encoder des Mac: schont den Prozessor",
            "PAP_Mouvement_1080p60_Apple": "Schnelle Bewegung (Spiel, ständiges Scrollen): 60 Bilder pro Sekunde",
            "PAP_Mouvement_1080p60_x264": "Schnelle Bewegung ohne Hardware-Encoder; braucht einen leistungsstarken Prozessor",
            "PAP_Pistes_separees_x264": "Projekt 5: Mischung, Stimme und Musik auf drei Spuren",
            "PAP_Emission_4pistes_Apple": "Projekt 10: Sendung auf vier Spuren aufgenommen (Mischung, Moderatorin, Gast, Musik)",
            "PAP_Emission_4pistes_x264": "Projekt 10 ohne Hardware-Encoder",
            "PAP_Direct_local_Apple": "Projekt 8: Probe eines Livestreams zum lokalen Server des Buchs, "
                                      "4.000 kbit/s, Ausgabemodus Einfach",
            "PAP_Direct_local_x264": "Gleiche Probe ohne Hardware-Encoder; Ausgabemodus Erweitert, "
                                     "um alle 2 s einen Keyframe festzulegen"}},
}


def texte(lg: str, champ: str, cle: str, defaut):
    """Texte du catalogue dans la langue des messages (repli : le texte français du catalogue)."""
    return CATALOGUE.get(lg, {}).get(champ, {}).get(cle, defaut)


def catalogue() -> dict:
    return json.loads((COMPAGNON / "modeles" / "catalogue.json").read_text(encoding="utf-8"))


def source_collection(c: dict, lg: str) -> Path:
    """Fichier de la collection : organisation du compagnon publié (collections/<langue>/<fichier>.json)
    ou organisation de production (collections/<groupe>/<langue>/<id>.json)."""
    for p in (COMPAGNON / "collections" / lg / f"{c['fichier']}.json", COMPAGNON / "collections" / c["groupe"] / lg / f"{c['id']}.json"):
        if p.exists():
            return p
    raise FileNotFoundError(f"collection {c['id']} ({lg}) introuvable dans {COMPAGNON / 'collections'}")


def chemins_medias(d) -> list[str]:
    """Tous les chemins « @@MEDIAS@@/… » d'une collection (sources, filtres, transitions, listes)."""
    out: list[str] = []
    if isinstance(d, dict):
        for v in d.values():
            out += chemins_medias(v)
    elif isinstance(d, list):
        for v in d:
            out += chemins_medias(v)
    elif isinstance(d, str) and d.startswith("@@MEDIAS@@/"):
        out.append(d[len("@@MEDIAS@@/"):])
    return out


def main() -> int:
    cat = catalogue()
    ids = [c["id"] for c in cat["collections"]]
    args = sys.argv[1:]                         # langue de l'aide (--help), lue avant l'analyse des options
    lm = next((args[i + 1] for i in range(len(args) - 1) if args[i] == "--langue"), "fr")
    lm = lm if lm in MESSAGES else "fr"         # langue des messages : en, de ; français pour fr, es, nl
    T = MESSAGES[lm]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("--langue", default="fr", choices=LANGUES, help=T["aide_langue"])
    ap.add_argument("--collections", nargs="*", default=ids, metavar="ID")
    ap.add_argument("--liste", action="store_true", help=T["aide_liste"])
    ap.add_argument("--enregistrements", type=Path, default=None)
    ap.add_argument("--sortie", type=Path, default=COMPAGNON / "a-importer")
    a = ap.parse_args()
    lm = a.langue if a.langue in MESSAGES else "fr"; T = MESSAGES[lm]
    if a.liste:
        for c in cat["collections"]:
            print(T["ligne_liste"].format(c['id'], c['chapitre'], texte(lm, "usage", c["id"], c['usage'])))
        return 0
    inconnus = [i for i in a.collections if i not in ids]
    if inconnus:
        print(T["inconnus"].format(", ".join(inconnus)))
        return 2
    medias = (COMPAGNON / "medias").resolve()
    sortie = a.sortie.expanduser().resolve()
    (sortie / "collections").mkdir(parents=True, exist_ok=True)
    enr = a.enregistrements.expanduser().resolve() if a.enregistrements else None
    manquants: set[str] = set()
    print(T["dossier"].format(sortie))
    for c in cat["collections"]:
        if c["id"] not in a.collections:
            continue
        txt = source_collection(c, a.langue).read_text(encoding="utf-8")
        d = json.loads(txt)
        # Défaut volontaire de l'exercice 15.1 : « fond_cours.png » ne doit pas être signalé comme absent.
        attendus = [m for m in chemins_medias(d) if not (c["id"] == "EXR-CH15-001" and m.endswith("fond_cours.png"))]
        manquants |= {m for m in attendus if not (medias / m).exists()}
        out = txt.replace("@@MEDIAS@@", medias.as_posix())
        (sortie / "collections" / f"{c['fichier']}.json").write_text(out, encoding="utf-8")
        print(T["collection"].format(d['name'], c['fichier']))
        for etape in texte(lm, "apres_import", c["id"], c["apres_import"]):
            print(T["apres"].format(etape))
    systeme = {"Darwin": "macOS", "Windows": "Windows", "Linux": "Linux"}.get(platform.system(), platform.system())
    m = charger_profils()
    if (sortie / "profils").exists():
        shutil.rmtree(sortie / "profils")
    for p in m["profils"]:
        if systeme not in p["systemes"]:
            continue
        nom = f"{m['prefixe'][a.langue]} — {p['titre'][a.langue]}"
        d = sortie / "profils" / p["dossier"]; d.mkdir(parents=True, exist_ok=True)
        for n, t in fichiers_profil(p, nom, enr).items():
            (d / n).write_text(t, encoding="utf-8")
        print(T["profil"].format(nom, p['dossier'], texte(lm, "objectif", p["dossier"], p['objectif'])))
    print(T["videos"] + (str(enr) if enr else T["defaut"]))
    if manquants:
        print(T["absents"] + ", ".join(sorted(manquants)))
        print(T["wav"])
        return 1
    print(T["fin"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
