# SPDX-License-Identifier: MIT
"""List the scenes; * marks the program scene."""
from commun import connecter

with connecter() as obs:
    rep = obs.requete("GetSceneList")
    active = rep["currentProgramSceneName"]
    # OBS lists them from the bottom to the top of the dock: reverse.
    for scene in reversed(rep["scenes"]):
        nom = scene["sceneName"]
        print("*" if nom == active else " ", nom)
