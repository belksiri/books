# SPDX-License-Identifier: MIT
"""Eine Quelle in einer Szene ein- oder ausblenden.

Aufruf: ex04_source.py "Szene" "Quelle" ja|nein
"""
import sys

from commun import connecter

scene, source, choix = sys.argv[1:4]
with connecter() as obs:
    # In einer Szene wird eine Quelle über eine Nummer angesprochen.
    num = obs.requete("GetSceneItemId", sceneName=scene,
                      sourceName=source)["sceneItemId"]
    obs.requete("SetSceneItemEnabled", sceneName=scene,
                sceneItemId=num, sceneItemEnabled=(choix == "ja"))
    vu = obs.requete("GetSceneItemEnabled", sceneName=scene,
                     sceneItemId=num)["sceneItemEnabled"]
    print(source + ":", "sichtbar" if vu else "ausgeblendet")
