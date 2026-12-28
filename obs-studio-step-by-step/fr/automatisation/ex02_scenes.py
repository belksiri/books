# SPDX-License-Identifier: MIT
"""Afficher la liste des scènes ; * marque la scène au programme."""
from commun import connecter

with connecter() as obs:
    rep = obs.requete("GetSceneList")
    active = rep["currentProgramSceneName"]
    # OBS donne la liste du bas vers le haut du dock : on l'inverse.
    for scene in reversed(rep["scenes"]):
        nom = scene["sceneName"]
        print("*" if nom == active else " ", nom)
