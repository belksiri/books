# SPDX-License-Identifier: MIT
"""Show every change of the program scene.

Usage: ex07_evenements.py [seconds]   (60 s by default)
"""
import sys

from commun import connecter

duree = float(sys.argv[1]) if len(sys.argv) > 1 else 60
SCENES = 4  # subscription mask: scene events
with connecter(abonnements=SCENES) as obs:
    print(f"Switch scenes in OBS ({duree:g} s)…", flush=True)
    for e in obs.ecouter(duree, {"CurrentProgramSceneChanged"}):
        print("Program:", e["eventData"]["sceneName"], flush=True)
