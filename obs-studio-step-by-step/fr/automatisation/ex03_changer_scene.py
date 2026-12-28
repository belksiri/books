# SPDX-License-Identifier: MIT
"""Mettre une scène au programme : ex03_changer_scene.py "Fin" """
import sys

from commun import connecter

nom = sys.argv[1]
with connecter() as obs:
    obs.requete("SetCurrentProgramScene", sceneName=nom)
    rep = obs.requete("GetCurrentProgramScene")
    print("Au programme :", rep["currentProgramSceneName"])
