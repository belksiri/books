# SPDX-License-Identifier: MIT
"""Afficher chaque changement de scène au programme.

Usage : ex07_evenements.py [secondes]   (60 s par défaut)
"""
import sys

from commun import connecter

duree = float(sys.argv[1]) if len(sys.argv) > 1 else 60
SCENES = 4  # masque d'abonnement : événements des scènes
with connecter(abonnements=SCENES) as obs:
    print(f"Changez de scène dans OBS ({duree:g} s)…", flush=True)
    for e in obs.ecouter(duree, {"CurrentProgramSceneChanged"}):
        print("Au programme :", e["eventData"]["sceneName"], flush=True)
