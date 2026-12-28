#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Médias du chapitre 13, générés localement et à l'identique (Pillow ; aucune donnée personnelle, aucune image de
personne réelle, aucun accès réseau). Le chapitre 12 réutilise les médias des chapitres 4 et 8 (aucun nouveau média).

  CH13  RES-CH13-001 decor-studio.png  décor de studio virtuel 1920 × 1080 : mur, sol, panneaux lumineux, écran encadré
                                       (zone de la diapositive : 872 × 490 px à partir de (134, 164))
        RES-CH13-002 bureau-studio.png bureau du présentateur, au premier plan, fond transparent (PNG avec alpha)

Le présentateur est la vidéo sur fond vert du chapitre 9 (RES-CH09-003) ; la diapositive, celle du chapitre 5.
Sortie : compagnon/medias/CH13/ et manifeste-medias-CH13.json (empreintes SHA-256). Licence des médias : CC0 1.0.
Usage : python3 generer_medias_groupe_d.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import generer_medias_groupe_b as B
from generer_medias_groupe_b import entree, manifeste

RACINE = B.RACINE
ECRAN = (120, 150, 1020, 656)          # cadre de l'écran (bord compris) ; zone utile 872 × 490 à (134, 164)


def decor(f: Path) -> None:
    l, h = 1920, 1080
    im = Image.new("RGB", (l, h)); px = im.load()
    for y in range(h):                                   # mur : bleu nuit vers bleu-vert ; sol plus sombre
        for x in range(l):
            if y < 820:
                k = x / l * 0.5 + y / 820 * 0.5
                px[x, y] = (int(18 + 12 * k), int(34 + 50 * k), int(64 + 46 * k))
            else:
                k = (y - 820) / 260
                px[x, y] = (int(22 - 8 * k), int(30 - 10 * k), int(44 - 14 * k))
    halo = Image.new("RGBA", (l, h), (0, 0, 0, 0)); d = ImageDraw.Draw(halo)
    for x0 in (1120, 1420, 1720):                        # panneaux lumineux verticaux, derrière le présentateur
        d.rounded_rectangle((x0, 120, x0 + 110, 760), 24, fill=(120, 190, 230, 70))
    halo = halo.filter(ImageFilter.GaussianBlur(18))
    im = Image.alpha_composite(im.convert("RGBA"), halo)
    d = ImageDraw.Draw(im)
    for x0 in (1120, 1420, 1720):
        d.rounded_rectangle((x0 + 30, 150, x0 + 80, 730), 18, fill=(150, 205, 235, 255))
    d.line((0, 820, l, 820), fill=(200, 100, 30, 255), width=6)               # plinthe orange de la charte
    x0, y0, x1, y1 = ECRAN
    d.rounded_rectangle((x0 + 8, y0 + 12, x1 + 8, y1 + 12), 14, fill=(8, 14, 24, 160))   # ombre
    d.rounded_rectangle(ECRAN, 14, fill=(24, 26, 30, 255))                    # bord de l'écran
    d.rectangle((x0 + 14, y0 + 14, x1 - 14, y1 - 14), fill=(52, 58, 66, 255))  # zone de la diapositive
    d.rectangle((560, y1, 580, 760), fill=(24, 26, 30, 255))                  # pied
    d.rounded_rectangle((470, 752, 670, 772), 8, fill=(24, 26, 30, 255))
    im.convert("RGB").save(f, optimize=True)


def bureau(f: Path) -> None:
    l, h = 1920, 1080
    im = Image.new("RGBA", (l, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(1130, 860), (1860, 860), (1900, 1080), (1090, 1080)], fill=(58, 66, 80, 255))      # façade
    d.polygon([(1110, 820), (1880, 820), (1860, 860), (1130, 860)], fill=(200, 100, 30, 255))     # plateau orange
    d.line((1110, 820, 1880, 820), fill=(235, 150, 80, 255), width=4)
    d.rectangle((1420, 900, 1560, 1000), fill=(42, 48, 60, 255))                                   # écusson sans texte
    im.save(f, optimize=True)


def main() -> None:
    d = RACINE / "medias" / "CH13"; d.mkdir(parents=True, exist_ok=True)
    a, b = d / "decor-studio.png", d / "bureau-studio.png"
    decor(a); bureau(b)
    manifeste(d, "CH13", [
        entree("RES-CH13-001", a, "Décor de studio virtuel 1920 × 1080 : mur, sol, trois panneaux lumineux, écran encadré "
                                  "(zone de la diapositive : 872 × 490 px à partir de (134, 164))", "Pillow (generer_medias_groupe_d.py, decor)"),
        entree("RES-CH13-002", b, "Bureau du présentateur, premier plan, PNG transparent 1920 × 1080 (plateau à y = 820)",
               "Pillow (generer_medias_groupe_d.py, bureau)")])
    print("CH13 :", a.name, b.name)


if __name__ == "__main__":
    main()
