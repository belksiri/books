# SPDX-License-Identifier: MIT
"""Vérifier qu'OBS est accessible et afficher sa version."""
from commun import connecter

with connecter() as obs:
    v = obs.requete("GetVersion")
    print("OBS Studio    :", v["obsVersion"])
    print("obs-websocket :", v["obsWebSocketVersion"])
    print("Requêtes      :", len(v["availableRequests"]))
