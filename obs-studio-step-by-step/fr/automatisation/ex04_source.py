# SPDX-License-Identifier: MIT
"""Afficher ou masquer une source dans une scène.

Usage : ex04_source.py "Scène" "Source" oui|non
"""
import sys

from commun import connecter

scene, source, choix = sys.argv[1:4]
with connecter() as obs:
    # Dans une scène, une source est désignée par un numéro.
    num = obs.requete("GetSceneItemId", sceneName=scene,
                      sourceName=source)["sceneItemId"]
    obs.requete("SetSceneItemEnabled", sceneName=scene,
                sceneItemId=num, sceneItemEnabled=(choix == "oui"))
    vu = obs.requete("GetSceneItemEnabled", sceneName=scene,
                     sceneItemId=num)["sceneItemEnabled"]
    print(source, ":", "visible" if vu else "masquée")
