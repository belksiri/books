#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérifie la portabilité d'une collection de scènes OBS (fichier JSON exporté).

Détecte : chemins absolus, noms de compte dans les chemins, fichiers manquants,
périphériques (identifiants audio/vidéo), sources propres à un système, filtres propres
à un matériel, types inconnus (extension tierce probable).
Option --corriger : réécrit les chemins d'une racine vers une autre et écrit une copie.

Les listes de types viennent du code d'OBS 33.0.3 (plugins/*). La classification Windows/Linux
s'appuie sur le code source d'OBS ; les vérifications pratiques ont été réalisées sous macOS.

Usage :
  verifier_collection.py COLLECTION.json [--json RAPPORT] [--prj02 CHAINES.json]
  verifier_collection.py COLLECTION.json --corriger ANCIENNE NOUVELLE --sortie COPIE.json
Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE.
Le rapport --json garde ses clés et ses valeurs françaises, quelle que soit la langue.
"""
from __future__ import annotations

import argparse, json, os, re, sys
from pathlib import Path

PROPRES = {
    "macOS": {"screen_capture", "display_capture", "window_capture", "sck_audio_capture",
              "coreaudio_input_capture", "coreaudio_output_capture", "av_capture_input",
              "av_capture_input_v2", "macos-avcapture", "macos-avcapture-fast", "syphon-input"},
    "Windows": {"monitor_capture", "game_capture", "wasapi_input_capture", "wasapi_output_capture",
                "wasapi_process_output_capture", "dshow_input", "text_gdiplus", "win_capture"},
    "Linux": {"xshm_input", "xcomposite_input", "pipewire-screen-capture-source",
              "pipewire-window-capture-source", "pipewire-camera-source", "pulse_input_capture",
              "pulse_output_capture", "alsa_input_capture", "jack_output_capture", "v4l2_input"},
}
# window_capture existe sous Windows et macOS avec des réglages incompatibles : classé « macOS » ici.
COMMUNS = {"scene", "group", "image_source", "color_source", "slideshow", "ffmpeg_source",
           "browser_source", "vlc_source", "text_ft2_source", "audio_line", "decklink-input"}
FILTRES_MATERIEL = {"nvidia_greenscreen_filter": "NVIDIA RTX (Windows)", "nvidia_audiofx_filter": "NVIDIA RTX (Windows)",
                    "nv_greenscreen_filter": "NVIDIA RTX (Windows)", "nv_audiofx_filter": "NVIDIA RTX (Windows)",
                    "nv_superres_filter": "NVIDIA RTX (Windows)"}
CLES_CHEMIN = {"file", "local_file", "path", "files", "css_file", "lut_file", "shader_file", "image_path"}
CLES_PERIPH = {"device", "device_id", "device_name", "display_uuid", "display", "application", "window",
               "owner_name", "window_name", "capture_type"}
RE_COMPTE = re.compile(r"^(/Users/|/home/|[A-Za-z]:\\Users\\)([^/\\]+)")

# Aide (--help) dans les autres langues ; en français, c'est la docstring du module.
AIDE = {
    "en": """Checks the portability of an OBS scene collection (exported JSON file).

Detects: absolute paths, account names in paths, missing files,
devices (audio/video identifiers), sources specific to one system, filters specific
to one piece of hardware, unknown types (probably a third-party plugin).
Option --corriger: rewrites paths from one root to another and writes a copy.

The lists of types come from the OBS 33.0.3 code (plugins/*). The Windows/Linux classification
is based on the OBS source code; the hands-on checks were carried out on macOS.

Usage:
  verifier_collection.py COLLECTION.json [--json REPORT] [--prj02 STRINGS.json]
  verifier_collection.py COLLECTION.json --corriger OLD NEW --sortie COPY.json
Language of the messages: --langue fr (default), en or de; otherwise the OBS_PAS_A_PAS_LANGUE variable.
The --json report keeps its French keys and values, whatever the language.
""",
    "de": """Prüft die Portabilität einer OBS-Szenensammlung (exportierte JSON-Datei).

Erkennt: absolute Pfade, Kontonamen in Pfaden, fehlende Dateien,
Geräte (Audio-/Videokennungen), systemspezifische Quellen, hardwarespezifische
Filter, unbekannte Typen (wahrscheinlich ein Plugin eines Drittanbieters).
Option --corriger: schreibt Pfade von einem Stammordner auf einen anderen um und speichert eine Kopie.

Die Typlisten stammen aus dem Code von OBS 33.0.3 (plugins/*). Die Einordnung Windows/Linux
stützt sich auf den Quellcode von OBS; die praktischen Prüfungen wurden unter macOS durchgeführt.

Aufruf:
  verifier_collection.py SAMMLUNG.json [--json BERICHT] [--prj02 TEXTE.json]
  verifier_collection.py SAMMLUNG.json --corriger ALT NEU --sortie KOPIE.json
Sprache der Meldungen: --langue fr (Standard), en oder de; sonst die Variable OBS_PAS_A_PAS_LANGUE.
Der --json-Bericht behält seine französischen Schlüssel und Werte, unabhängig von der Sprache.
""",
}

# Messages affichés, par langue. Les constats gardent leurs valeurs françaises dans le rapport JSON ;
# seul l'affichage est traduit (tables GRAVITES et NATURES).
MESSAGES = {
    "fr": {"aide_prj02": "contrôles du projet 2 (chaînes GROUPE-B.<langue>.json)",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "sortie": "--sortie est obligatoire avec --corriger (l'original n'est jamais modifié)",
           "reecrits": "{} chemin(s) réécrit(s) → {}",
           "collection": "Collection « {} » : {} sources ; constats : {}", "aucun": "aucun",
           "constat": "  [{}] {} — {} : {}", "prj02": "  PRJ-02 :"},
    "en": {"aide_prj02": "Project 2 checks (strings file GROUPE-B.<language>.json)",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "sortie": "--sortie is required with --corriger (the original is never modified)",
           "reecrits": "{} path(s) rewritten → {}",
           "collection": "Collection “{}”: {} sources; findings: {}", "aucun": "none",
           "constat": "  [{}] {} — {}: {}", "prj02": "  PRJ-02:"},
    "de": {"aide_prj02": "Prüfungen für Projekt 2 (Textdatei GROUPE-B.<Sprache>.json)",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "sortie": "--sortie ist zusammen mit --corriger erforderlich (das Original wird nie verändert)",
           "reecrits": "{} Pfad(e) umgeschrieben → {}",
           "collection": "Sammlung „{}“: {} Quellen; Befunde: {}", "aucun": "keine",
           "constat": "  [{}] {} — {}: {}", "prj02": "  PRJ-02:"},
}
GRAVITES = {
    "en": {"système": "system", "extension": "plugin", "chemin": "path", "personnel": "personal",
           "manquant": "missing", "périphérique": "device", "matériel": "hardware"},
    "de": {"système": "System", "extension": "Plugin", "chemin": "Pfad", "personnel": "persönlich",
           "manquant": "fehlt", "périphérique": "Gerät", "matériel": "Hardware"},
}
NATURES = {  # début du libellé français → traduction (la suite, nom de système ou de filtre, est gardée)
    "en": {"source propre à ": "source specific to ", "type inconnu (extension tierce probable)":
           "unknown type (probably a third-party plugin)", "chemin absolu": "absolute path",
           "nom de compte dans le chemin": "account name in the path",
           "fichier introuvable sur ce poste": "file not found on this computer",
           "identifiant de périphérique ou de fenêtre": "device or window identifier", "filtre ": "filter "},
    "de": {"source propre à ": "Quelle nur für ", "type inconnu (extension tierce probable)":
           "unbekannter Typ (wahrscheinlich ein Plugin eines Drittanbieters)", "chemin absolu": "absoluter Pfad",
           "nom de compte dans le chemin": "Kontoname im Pfad",
           "fichier introuvable sur ce poste": "Datei auf diesem Computer nicht gefunden",
           "identifiant de périphérique ou de fenêtre": "Geräte- oder Fensterkennung", "filtre ": "Filter "},
}


def traduire_nature(nature: str, lg: str) -> str:
    for fr, autre in NATURES.get(lg, {}).items():
        if nature.startswith(fr):
            return autre + nature[len(fr):]
    return nature


def traduire_detail(detail: str, lg: str) -> str:
    """« clé : « compte » » (typographie française) → « clé: “compte” » en anglais, « clé: „compte“ » en allemand."""
    m = re.match(r"^(.*) : « (.*) »$", detail or "")
    if lg == "fr" or not m:
        return detail
    return f"{m.group(1)}: “{m.group(2)}”" if lg == "en" else f"{m.group(1)}: „{m.group(2)}“"

LANGUES = ("fr", "en", "de")


def langue_messages() -> str:
    """Langue des messages : option --langue fr|en|de, sinon variable OBS_PAS_A_PAS_LANGUE, sinon fr."""
    args = sys.argv[1:]
    for i, x in enumerate(args):
        if x.startswith("--langue="):
            return x.split("=", 1)[1] if x.split("=", 1)[1] in LANGUES else "fr"
        if x == "--langue" and i + 1 < len(args):
            return args[i + 1] if args[i + 1] in LANGUES else "fr"
    lg = os.environ.get("OBS_PAS_A_PAS_LANGUE", "").strip().lower()[:2]
    return lg if lg in LANGUES else "fr"



def base_id(src: dict) -> str:
    return re.sub(r"_v\d+$", "", src.get("id", ""))


def chemins(settings, prefixe=""):
    for k, v in (settings or {}).items():
        if isinstance(v, dict):
            yield from chemins(v, prefixe + k + ".")
        elif isinstance(v, list):
            for i, e in enumerate(v):
                if isinstance(e, dict) and "value" in e and isinstance(e["value"], str):
                    yield prefixe + f"{k}[{i}]", e["value"]
        elif isinstance(v, str) and k in CLES_CHEMIN and v:
            yield prefixe + k, v


def analyser(col: dict) -> dict:
    constats = []
    def noter(gravite, source, nature, detail):
        constats.append({"gravite": gravite, "source": source, "nature": nature, "detail": detail})
    for s in col.get("sources", []):
        nom, b = s.get("name", "?"), base_id(s)
        for sysn, ids in PROPRES.items():
            if b in ids:
                noter("système", nom, f"source propre à {sysn}", s.get("id"))
        if b not in COMMUNS and not any(b in ids for ids in PROPRES.values()):
            noter("extension", nom, "type inconnu (extension tierce probable)", s.get("id"))
        for cle, val in chemins(s.get("settings")):
            p = Path(val)
            if p.is_absolute() or re.match(r"^[A-Za-z]:\\", val):
                noter("chemin", nom, "chemin absolu", f"{cle} = {val}")
                m = RE_COMPTE.match(val)
                if m and m.group(2) not in ("Shared",):     # /Users/Shared : dossier partagé de macOS, pas un compte
                    noter("personnel", nom, "nom de compte dans le chemin", f"{cle} : « {m.group(2)} »")
                if not p.exists():
                    noter("manquant", nom, "fichier introuvable sur ce poste", f"{cle} = {val}")
        for cle in CLES_PERIPH & set((s.get("settings") or {}).keys()):
            noter("périphérique", nom, "identifiant de périphérique ou de fenêtre", f"{cle} = {s['settings'][cle]}")
        for f in s.get("filters", []):
            fb = base_id(f)
            if fb in FILTRES_MATERIEL:
                noter("matériel", nom, f"filtre {FILTRES_MATERIEL[fb]}", f.get("id"))
    resume = {}
    for c in constats:
        resume[c["gravite"]] = resume.get(c["gravite"], 0) + 1
    return {"collection": col.get("name"), "sources": len(col.get("sources", [])),
            "resume": resume, "constats": constats,
            "avertissement": "Classement Windows/Linux d'après le code source d'OBS 33.0.3."}


def controler_prj02(col: dict, chaines: dict) -> dict:
    """PRJ-02 (07_PRACTICAL_PROJECTS) : les quatre scènes nommées selon la convention, une scène imbriquée ou une
    source réutilisée par référence, un groupe. Les noms attendus viennent du fichier de chaînes de la langue."""
    scenes = {s["name"]: s for s in col.get("sources", []) if base_id(s) == "scene"}
    groupes = col.get("groups", [])
    attendues = [chaines[k] for k in ("sc_accueil", "sc_ecran", "sc_ecran_interv", "sc_fin")]
    elements = {n: [i["name"] for i in s["settings"].get("items", [])] for n, s in scenes.items()}
    imbriquee = any(e in scenes for items in elements.values() for e in items)
    usages = {}
    for items in elements.values():
        for e in set(items):
            usages[e] = usages.get(e, 0) + 1
    reference = any(n not in scenes and k > 1 for n, k in usages.items())
    r = {"scenes_attendues_presentes": {n: n in scenes for n in attendues}, "scene_imbriquee": imbriquee,
         "source_par_reference": reference, "groupe": [g["name"] for g in groupes]}
    r["conforme"] = all(r["scenes_attendues_presentes"].values()) and (imbriquee or reference) and bool(groupes)
    return r


def corriger(col: dict, ancienne: str, nouvelle: str) -> tuple[dict, int]:
    n = 0
    def r(o):
        nonlocal n
        if isinstance(o, dict):
            return {k: r(v) for k, v in o.items()}
        if isinstance(o, list):
            return [r(v) for v in o]
        if isinstance(o, str) and o.startswith(ancienne):
            n += 1
            return nouvelle + o[len(ancienne):]
        return o
    return r(col), n


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=AIDE.get(lg, __doc__), formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("collection", type=Path)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--corriger", nargs=2, metavar=("ANCIENNE", "NOUVELLE"))
    ap.add_argument("--sortie", type=Path)
    ap.add_argument("--prj02", type=Path, metavar="CHAINES", help=T["aide_prj02"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    col = json.loads(a.collection.read_text(encoding="utf-8"))
    if a.corriger:
        if not a.sortie:
            sys.exit(T["sortie"])
        neuve, n = corriger(col, *a.corriger)
        a.sortie.write_text(json.dumps(neuve, ensure_ascii=False, indent=4), encoding="utf-8")
        print(T["reecrits"].format(n, a.sortie))
        col = neuve
    rap = analyser(col)
    if a.prj02:
        rap["prj02"] = controler_prj02(col, json.loads(a.prj02.read_text(encoding="utf-8")))
    if a.json:
        a.json.write_text(json.dumps(rap, ensure_ascii=False, indent=2), encoding="utf-8")
    resume = {GRAVITES.get(lg, {}).get(k, k): n for k, n in rap["resume"].items()}
    print(T["collection"].format(rap['collection'], rap['sources'], resume or T["aucun"]))
    for c in rap["constats"]:
        print(T["constat"].format(GRAVITES.get(lg, {}).get(c['gravite'], c['gravite']), c['source'],
                                  traduire_nature(c['nature'], lg), traduire_detail(c['detail'], lg)))
    if "prj02" in rap:
        print(T["prj02"], json.dumps(rap["prj02"], ensure_ascii=False))
    return 1 if any(c["gravite"] in ("manquant",) for c in rap["constats"]) or not rap.get("prj02", {"conforme": True})["conforme"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
