# SPDX-License-Identifier: MIT
"""Jeden Wechsel der Szene im Programm anzeigen.

Aufruf: ex07_evenements.py [Sekunden]   (Standard: 60 s)
"""
import sys

from commun import connecter

duree = float(sys.argv[1]) if len(sys.argv) > 1 else 60
SCENES = 4  # Abonnementmaske: Ereignisse der Szenen
with connecter(abonnements=SCENES) as obs:
    print(f"Wechseln Sie in OBS die Szene ({duree:g} s) …", flush=True)
    for e in obs.ecouter(duree, {"CurrentProgramSceneChanged"}):
        print("Im Programm:", e["eventData"]["sceneName"], flush=True)
