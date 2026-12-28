#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Lecteur de journal d'OBS (chapitre 15) — OBS Studio, pas à pas.

Résume un fichier journal d'OBS : système, réglages vidéo, sorties arrêtées et leurs pertes d'images, budget de rendu
(profileur affiché à la fermeture d'OBS), puis les vraies alertes, en écartant le « bruit » habituel (modules de cartes
d'acquisition absentes, textes de langue manquants). Avec --anonymiser, écrit une copie du journal sans votre dossier
personnel, votre nom de compte ni les adresses du réseau local : relisez-la quand même avant de la partager.

Prérequis : Python 3.9 ou plus récent ; aucune bibliothèque à installer.
Usage :
  python3 lire_journal.py                 (dernier journal d'OBS de ce compte)
  python3 lire_journal.py FICHIER.txt [--anonymiser COPIE.txt]
Journaux d'OBS : macOS ~/Library/Application Support/obs-studio/logs ; Windows %APPDATA%\\obs-studio\\logs ;
Linux ~/.config/obs-studio/logs (ou le menu Aide › Fichiers journaux › Afficher les fichiers de log).
Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE.
"""
from __future__ import annotations

import argparse, os, re, sys
from pathlib import Path

BRUIT = ("Failed to initialize module 'aja", "Failed to initialize module 'decklink", "DeckLink iterator could not be created",
         "Failed to load 'en-US' text for module", "No AJA devices found", "[hotkeys-cocoa]: No event permissions")
ALERTE = re.compile(r"\b(error|warning|failed|failure|could not|unable|not found|invalid|missing)\b", re.I)
# Messages affichés, par langue (les noms d'options et les codes de sortie ne changent pas).
MESSAGES = {
    "fr": {"description": "Résume un journal d'OBS Studio.", "aide_anonymiser": "écrit une copie anonymisée du journal",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "aucun": "Aucun journal dans {}", "journal": "Journal : {}",
           "sections": ("Système", "Vidéo (derniers réglages)", "Sorties", "Budget de rendu (fermeture d'OBS)"),
           "rien": "(rien dans ce journal)", "alertes": "\n== Alertes ({} ; {} ligne(s) de bruit habituel écartée(s))",
           "aucune": "(aucune)", "copie": "\nCopie anonymisée : {} (relisez-la avant de la partager)",
           "compte": "<compte>", "adresse": "<adresse locale>"},
    "en": {"description": "Summarizes an OBS Studio log.", "aide_anonymiser": "writes an anonymized copy of the log",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "aucun": "No log in {}", "journal": "Log: {}",
           "sections": ("System", "Video (latest settings)", "Outputs", "Render budget (when OBS closed)"),
           "rien": "(nothing in this log)", "alertes": "\n== Alerts ({}; {} line(s) of usual noise set aside)",
           "aucune": "(none)", "copie": "\nAnonymized copy: {} (read it again before sharing it)",
           "compte": "<account>", "adresse": "<local address>"},
    "de": {"description": "Fasst ein Log von OBS Studio zusammen.", "aide_anonymiser": "schreibt eine anonymisierte Kopie des Logs",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "aucun": "Kein Log in {}", "journal": "Log: {}",
           "sections": ("System", "Video (letzte Einstellungen)", "Ausgaben", "Render-Budget (beim Beenden von OBS)"),
           "rien": "(nichts in diesem Log)", "alertes": "\n== Warnungen ({}; {} Zeile(n) mit üblichem Rauschen ausgeblendet)",
           "aucune": "(keine)", "copie": "\nAnonymisierte Kopie: {} (lesen Sie sie vor dem Weitergeben noch einmal durch)",
           "compte": "<Konto>", "adresse": "<lokale Adresse>"},
}
IP_LOCALE = re.compile(r"\b(?:10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|192\.168)\.\d{1,3}\.\d{1,3}\b|\bfe80:[0-9a-f:]+", re.I)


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


def dossier_journaux() -> Path:
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/obs-studio/logs"
    if os.name == "nt":
        return Path(os.environ.get("APPDATA", "")) / "obs-studio/logs"
    return Path.home() / ".config/obs-studio/logs"


def anonymiser(txt: str, lg: str = "fr") -> str:
    compte = Path.home().name
    txt = txt.replace(str(Path.home()), "~")
    if len(compte) > 2:
        txt = re.sub(rf"\b{re.escape(compte)}\b", MESSAGES[lg]["compte"], txt)
    return IP_LOCALE.sub(MESSAGES[lg]["adresse"], txt)


def resumer(lignes: list[str]) -> dict:
    corps = [l[14:] if re.match(r"\d\d:\d\d:\d\d\.\d{3}: ", l) else l for l in lignes]
    r = {"systeme": [], "video": [], "sorties": [], "rendu": [], "alertes": [], "bruit": 0}
    for i, l in enumerate(corps):
        s = l.strip()
        if s.startswith(("OBS ", "OS Version", "OS Name", "CPU Name", "Physical Memory", "Model Identifier")) or "Permission for" in s:
            r["systeme"].append(s)
        elif s == "video settings reset:":
            r["video"] = [x.strip() for x in corps[i + 1:i + 7] if x.startswith("\t")]
        elif re.search(r"Output '.*': (stopping|Total frames output|Number of (dropped|lagged|skipped))|skipped frames due to encoding lag|"
                       r"lagged frames due to rendering|dropped frames due to insufficient", s):
            r["sorties"].append(s)
        elif s.startswith("obs_graphics_thread(") and "below" in s:
            r["rendu"].append(s)
        elif any(b in s for b in BRUIT):
            r["bruit"] += 1
        elif ALERTE.search(s) and not s.startswith(("┣", "┗", "┃")):
            r["alertes"].append(s)
    return r


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("fichier", nargs="?", type=Path)
    ap.add_argument("--anonymiser", type=Path, metavar="COPIE", help=T["aide_anonymiser"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    f = a.fichier
    if f is None:
        journaux = sorted(dossier_journaux().glob("*.txt"), key=lambda p: p.stat().st_mtime)
        if not journaux:
            print(T["aucun"].format(dossier_journaux())); return 1
        f = journaux[-1]
    txt = f.read_text(encoding="utf-8", errors="replace")
    r = resumer(txt.splitlines())
    print(T["journal"].format(anonymiser(f.name, lg)))
    for titre, cle in zip(T["sections"], ("systeme", "video", "sorties", "rendu")):
        print(f"\n== {titre}")
        for l in r[cle] or [T["rien"]]:
            print("  " + anonymiser(l, lg)[:150])
    print(T["alertes"].format(len(r['alertes']), r['bruit']))
    for l in r["alertes"][:40] or [T["aucune"]]:
        print("  " + anonymiser(l, lg)[:150])
    if a.anonymiser:
        a.anonymiser.write_text(anonymiser(txt, lg), encoding="utf-8")
        print(T["copie"].format(a.anonymiser))
    return 0


if __name__ == "__main__":
    sys.exit(main())
