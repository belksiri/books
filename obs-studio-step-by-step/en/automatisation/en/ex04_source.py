# SPDX-License-Identifier: MIT
"""Show or hide a source in a scene.

Usage: ex04_source.py "Scene" "Source" yes|no
"""
import sys

from commun import connecter

scene, source, choix = sys.argv[1:4]
with connecter() as obs:
    # In a scene, a source is identified by a number.
    num = obs.requete("GetSceneItemId", sceneName=scene,
                      sourceName=source)["sceneItemId"]
    obs.requete("SetSceneItemEnabled", sceneName=scene,
                sceneItemId=num, sceneItemEnabled=(choix == "yes"))
    vu = obs.requete("GetSceneItemEnabled", sceneName=scene,
                     sceneItemId=num)["sceneItemEnabled"]
    print(source + ":", "visible" if vu else "hidden")
