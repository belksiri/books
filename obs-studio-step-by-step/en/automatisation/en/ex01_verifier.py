# SPDX-License-Identifier: MIT
"""Check that OBS can be reached and show its version."""
from commun import connecter

with connecter() as obs:
    v = obs.requete("GetVersion")
    print("OBS Studio:   ", v["obsVersion"])
    print("obs-websocket:", v["obsWebSocketVersion"])
    print("Requests:     ", len(v["availableRequests"]))
