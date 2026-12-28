# SPDX-License-Identifier: MIT
"""Prüfen, ob OBS erreichbar ist, und seine Version anzeigen."""
from commun import connecter

with connecter() as obs:
    v = obs.requete("GetVersion")
    print("OBS Studio:   ", v["obsVersion"])
    print("obs-websocket:", v["obsWebSocketVersion"])
    print("Anfragen:     ", len(v["availableRequests"]))
