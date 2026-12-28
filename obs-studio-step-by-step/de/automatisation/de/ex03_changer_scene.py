# SPDX-License-Identifier: MIT
"""Eine Szene ins Programm nehmen: ex03_changer_scene.py "Ende" """
import sys

from commun import connecter

nom = sys.argv[1]
with connecter() as obs:
    obs.requete("SetCurrentProgramScene", sceneName=nom)
    rep = obs.requete("GetCurrentProgramScene")
    print("Im Programm:", rep["currentProgramSceneName"])
