#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Horloge au millième de seconde, pour mesurer la latence d'un direct (livre « OBS Studio — Pas à pas », chapitre 12).

Principe : OBS capture cette fenêtre et l'envoie au serveur ; le lecteur (ffplay, VLC) affiche le flux reçu.
Placez la fenêtre de l'horloge et celle du lecteur côte à côte, puis faites une capture d'écran des deux
(⇧⌘4 sur Mac) : la latence est la différence entre l'heure de l'horloge et l'heure affichée dans le lecteur.

Python 3 seul (tkinter). Aucune donnée personnelle, aucun accès réseau.
Usage : python3 horloge.py [--langue fr|en|de|es|nl] [--position 640x180+100+100]
"""
from __future__ import annotations

import argparse
import time
import tkinter as tk

TITRES = {"fr": "Horloge — OBS Pas à pas", "en": "Clock — OBS Step by Step", "de": "Uhr — OBS Schritt für Schritt",
          "es": "Reloj — OBS Paso a paso", "nl": "Klok — OBS Stap voor stap"}


def main() -> None:
    ap = argparse.ArgumentParser(description="Horloge au millième de seconde")
    ap.add_argument("--langue", default="fr", choices=sorted(TITRES))
    ap.add_argument("--position", default="640x180+100+100", help="LARGEURxHAUTEUR+X+Y, en points")
    a = ap.parse_args()
    fen = tk.Tk()
    fen.title(TITRES[a.langue])
    fen.geometry(a.position)
    fen.configure(bg="white")
    etiquette = tk.Label(fen, text="", font=("Menlo", 44, "bold"), fg="#1f4e8c", bg="white")
    etiquette.pack(expand=True, fill="both")

    def tic() -> None:
        t = time.time()
        etiquette.configure(text=time.strftime("%H:%M:%S", time.localtime(t)) + f".{int(t * 1000) % 1000:03d}")
        fen.after(10, tic)

    tic()
    fen.mainloop()


if __name__ == "__main__":
    main()
