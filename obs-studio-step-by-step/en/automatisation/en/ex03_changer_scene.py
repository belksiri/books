# SPDX-License-Identifier: MIT
"""Put a scene on program: ex03_changer_scene.py "End" """
import sys

from commun import connecter

nom = sys.argv[1]
with connecter() as obs:
    obs.requete("SetCurrentProgramScene", sceneName=nom)
    rep = obs.requete("GetCurrentProgramScene")
    print("Program:", rep["currentProgramSceneName"])
