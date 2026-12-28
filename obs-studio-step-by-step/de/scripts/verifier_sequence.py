#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérificateur de séquence (chapitre 10, exercice 10.1) — OBS Studio, pas à pas.

Lit un enregistrement des cinq plans du compagnon (medias/CH10/plan-1.png … plan-5.png), reconnaît le plan
affiché dix fois par seconde d'après sa couleur, et compare l'enchaînement obtenu à l'ordre imposé.

Prérequis : Python 3.9 ou plus récent ; FFmpeg (« ffmpeg ») dans le terminal. Aucune bibliothèque à installer.
Usage :
  python3 verifier_sequence.py FICHIER --ordre 1 3 2 5 4 [--duree-min 3]
  --duree-min : durée minimale de chaque plan, en secondes (un plan plus court est signalé)
  --langue    : langue des messages, fr (défaut), en ou de ; sinon variable OBS_PAS_A_PAS_LANGUE
Résultat : la liste des plans vus, avec leurs heures, puis « RÉUSSI » (code 0) ou « À REVOIR » (code 1).
"""
from __future__ import annotations

import argparse, os, shutil, subprocess, sys
from pathlib import Path

# couleur de fond de chaque plan (generer_medias_groupe_c.py) ; le chiffre blanc est exclu de la mesure
PLANS = {1: (31, 78, 140), 2: (27, 127, 107), 3: (200, 100, 30), 4: (118, 72, 160), 5: (60, 64, 72)}
L, H = 64, 36                                       # image réduite analysée

# Messages affichés, par langue (les noms d'options et les codes de sortie ne changent pas).
MESSAGES = {
    "fr": {"description": "Vérifie l'enchaînement des cinq plans de l'exercice 10.1.",
           "aide_ordre": "ordre imposé, par exemple 1 3 2 5 4",
           "aide_duree_min": "durée minimale de chaque plan, en secondes (défaut : 3)",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg introuvable : installez-le, puis relancez.",
           "plan": "  plan {}   {:6.1f} s → {:6.1f} s   ({:.1f} s)",
           "vu": "Ordre vu      :", "aucun": "aucun plan reconnu", "impose": "Ordre imposé  :",
           "courts": "Plans trop courts :", "court": "plan {} à {:.1f} s", "ok": "RÉUSSI", "ko": "À REVOIR"},
    "en": {"description": "Checks the sequence of the five shots of exercise 10.1.",
           "aide_ordre": "required order, for example 1 3 2 5 4",
           "aide_duree_min": "minimum duration of each shot, in seconds (default: 3)",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "ffmpeg": "FFmpeg not found: install it, then run the script again.",
           "plan": "  shot {}   {:6.1f} s → {:6.1f} s   ({:.1f} s)",
           "vu": "Order seen     :", "aucun": "no shot recognized", "impose": "Required order :",
           "courts": "Shots too short:", "court": "shot {} at {:.1f} s", "ok": "PASSED", "ko": "NEEDS REVIEW"},
    "de": {"description": "Prüft die Abfolge der fünf Einstellungen aus Übung 10.1.",
           "aide_ordre": "vorgegebene Reihenfolge, zum Beispiel 1 3 2 5 4",
           "aide_duree_min": "Mindestdauer jeder Einstellung in Sekunden (Standard: 3)",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg nicht gefunden: Installieren Sie es und starten Sie das Skript erneut.",
           "plan": "  Einstellung {}   {:6.1f} s → {:6.1f} s   ({:.1f} s)",
           "vu": "Erkannte Reihenfolge   :", "aucun": "keine Einstellung erkannt", "impose": "Vorgegebene Reihenfolge:",
           "courts": "Zu kurze Einstellungen:", "court": "Einstellung {} bei {:.1f} s", "ok": "BESTANDEN", "ko": "PRÜFEN"},
}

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


def images(f: Path, ips: float):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"fps={ips},scale={L}:{H}:flags=area", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = L * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield b
    p.wait()


def reconnaitre(b: bytes) -> tuple[int | None, float]:
    """Plan le plus proche (moyenne de la bande de gauche, sans le chiffre) et son écart ; None si aucun n'est proche."""
    px = [b[(y * L + x) * 3:(y * L + x) * 3 + 3] for y in range(H) for x in range(0, 12)]
    moy = [sum(p[i] for p in px) / len(px) for i in range(3)]
    n, e = min(((k, sum((moy[i] - c[i]) ** 2 for i in range(3)) ** 0.5) for k, c in PLANS.items()), key=lambda x: x[1])
    return (n if e < 18 else None), e


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("fichier", type=Path)
    ap.add_argument("--ordre", nargs="+", type=int, required=True, help=T["aide_ordre"])
    ap.add_argument("--duree-min", type=float, default=3.0, help=T["aide_duree_min"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        print(T["ffmpeg"]); return 2
    ips = 10.0
    vus: list[list] = []                            # [plan, début, fin]
    for i, b in enumerate(images(a.fichier, ips)):
        n, _ = reconnaitre(b); t = i / ips
        if n is None:                               # image de transition (mélange de deux plans) : ignorée
            continue
        if vus and vus[-1][0] == n:
            vus[-1][2] = t
        else:
            vus.append([n, t, t])
    ordre = [v[0] for v in vus]
    courts = [v for v in vus[:-1] if v[2] - v[1] + 1 / ips < a.duree_min]
    for n, t0, t1 in vus:
        print(T["plan"].format(n, t0, t1, t1 - t0 + 1 / ips))
    print(T["vu"], " ".join(map(str, ordre)) or T["aucun"])
    print(T["impose"], " ".join(map(str, a.ordre)))
    if courts:
        print(T["courts"], ", ".join(T["court"].format(v[0], v[1]) for v in courts))
    ok = ordre == a.ordre and not courts
    print(T["ok"] if ok else T["ko"])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
