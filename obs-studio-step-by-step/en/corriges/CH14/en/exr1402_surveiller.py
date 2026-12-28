# SPDX-License-Identifier: MIT
"""Answer key: monitor a recording every 5 seconds."""
import time

from commun import connecter

PAS = 5  # seconds between two readings


def pertes(s):
    return s["renderSkippedFrames"], s["outputSkippedFrames"]


with connecter() as obs:
    if not obs.requete("GetRecordStatus")["outputActive"]:
        raise SystemExit("No recording in progress.")
    rendu0, encod0 = pertes(obs.requete("GetStats"))
    while True:
        etat = obs.requete("GetRecordStatus")
        if not etat["outputActive"]:
            print("Recording stopped.")
            break
        rendu, encod = pertes(obs.requete("GetStats"))
        rendu, encod = rendu - rendu0, encod - encod0
        alerte = "  ← frames lost" if rendu or encod else ""
        print(f"{etat['outputTimecode'][:8]}  render {rendu}"
              f"  encoding {encod}{alerte}", flush=True)
        time.sleep(PAS)
