# SPDX-License-Identifier: MIT
"""Die Szenen auflisten; * markiert die Szene im Programm."""
from commun import connecter

with connecter() as obs:
    rep = obs.requete("GetSceneList")
    active = rep["currentProgramSceneName"]
    # OBS liefert die Liste von unten nach oben im Dock: umkehren.
    for scene in reversed(rep["scenes"]):
        nom = scene["sceneName"]
        print("*" if nom == active else " ", nom)
