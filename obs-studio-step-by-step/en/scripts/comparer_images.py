#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Comparaison d'une image à l'image cible, avec une tolérance (chapitre 9, projet 4) — OBS Studio, pas à pas.

Les deux images sont ramenées à 480 × 270 ; on compte, dans chaque quart de l'image, la part des pixels dont la
couleur s'écarte de plus de SEUIL (sur 255) de la cible. Le verdict porte sur le quart le plus différent : une
erreur limitée à un coin (webcam non corrigée, bandeau absent) n'est pas noyée dans le reste de l'image. Les zones
animées (bouche de l'intervenant, étincelles) changent d'une image à l'autre : une petite part de pixels
différents est donc normale. Limite : un écart de couleur plus faible que SEUIL n'est pas vu (par exemple des
coins de webcam gris clair sur un fond gris clair).

Prérequis : Python 3.9 ou plus récent et la bibliothèque Pillow (python3 -m pip install Pillow), ou FFmpeg à défaut.
Usage :
  python3 comparer_images.py MON-IMAGE.png CIBLE.png [--seuil 40] [--tolerance 6] [--ecarts ecarts.png]
  --tolerance : part maximale de pixels différents dans chaque quart, en %
  --ecarts    : enregistre une image des écarts (pixels différents en rouge)
  --langue    : langue des messages, fr (défaut), en ou de ; sinon variable OBS_PAS_A_PAS_LANGUE
Résultat : la part de pixels différents par quart d'image, puis « CONFORME » (code 0) ou « À REVOIR » (code 1).
"""
from __future__ import annotations

import argparse, os, subprocess, sys
from pathlib import Path

L, H = 480, 270

# Messages affichés, par langue (les noms d'options ne changent pas).
MESSAGES = {
    "fr": {"description": "Compare une image à l'image cible.",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "quarts": ("haut gauche", "haut droit", "bas gauche", "bas droit"), "ensemble": "ensemble",
           "ligne_quart": "  {nom:12} {v:5.1f} % de pixels différents",
           "pire": "  quart le plus différent : {pire}, {v:.1f} % (tolérance {t} %)",
           "ecarts": "Écarts :", "ok": "CONFORME", "ko": "À REVOIR"},
    "en": {"description": "Compares an image with the target image.",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "quarts": ("top left", "top right", "bottom left", "bottom right"), "ensemble": "overall",
           "ligne_quart": "  {nom:12} {v:5.1f} % of pixels differ",
           "pire": "  most different quarter: {pire}, {v:.1f} % (tolerance {t} %)",
           "ecarts": "Differences:", "ok": "PASSED", "ko": "NEEDS REVIEW"},
    "de": {"description": "Vergleicht ein Bild mit dem Zielbild.",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "quarts": ("oben links", "oben rechts", "unten links", "unten rechts"), "ensemble": "gesamt",
           "ligne_quart": "  {nom:12} {v:5.1f} % abweichende Pixel",
           "pire": "  am stärksten abweichendes Viertel: {pire}, {v:.1f} % (Toleranz {t} %)",
           "ecarts": "Abweichungen:", "ok": "BESTANDEN", "ko": "PRÜFEN"},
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


def lire(f: Path) -> bytes:
    try:
        from PIL import Image
        return Image.open(f).convert("RGB").resize((L, H), Image.BOX).tobytes()
    except ImportError:
        return subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"scale={L}:{H}:flags=area", "-f", "rawvideo",
                               "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("image", type=Path); ap.add_argument("cible", type=Path)
    ap.add_argument("--seuil", type=int, default=40); ap.add_argument("--tolerance", type=float, default=6.0)
    ap.add_argument("--ecarts", type=Path)
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    x, y = lire(a.image), lire(a.cible)
    diff = [max(abs(x[i + k] - y[i + k]) for k in range(3)) > a.seuil for i in range(0, len(x), 3)]
    total = 100 * sum(diff) / len(diff)
    quarts = {}
    for nom, (x0, y0) in zip(T["quarts"], ((0, 0), (L // 2, 0), (0, H // 2), (L // 2, H // 2))):
        z = [diff[(yy * L) + xx] for yy in range(y0, y0 + H // 2) for xx in range(x0, x0 + L // 2)]
        quarts[nom] = 100 * sum(z) / len(z)
    for nom, v in quarts.items():
        print(T["ligne_quart"].format(nom=nom, v=v))
    print(f"  {T['ensemble']:12} {total:5.1f} %")
    pire = max(quarts, key=quarts.get)
    print(T["pire"].format(pire=pire, v=quarts[pire], t=a.tolerance))
    if a.ecarts:
        from PIL import Image
        im = Image.frombytes("RGB", (L, H), y).convert("L").convert("RGB")
        px = im.load()
        for i, d in enumerate(diff):
            if d:
                px[i % L, i // L] = (230, 30, 30)
        im.save(a.ecarts); print(T["ecarts"], a.ecarts)
    ok = max(quarts.values()) <= a.tolerance
    print(T["ok"] if ok else T["ko"])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
