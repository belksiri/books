# SPDX-License-Identifier: MIT
"""Lösung: eine Aufnahme alle 5 Sekunden überwachen."""
import time

from commun import connecter

PAS = 5  # Sekunden zwischen zwei Messungen


def pertes(s):
    return s["renderSkippedFrames"], s["outputSkippedFrames"]


with connecter() as obs:
    if not obs.requete("GetRecordStatus")["outputActive"]:
        raise SystemExit("Keine laufende Aufnahme.")
    rendu0, encod0 = pertes(obs.requete("GetStats"))
    while True:
        etat = obs.requete("GetRecordStatus")
        if not etat["outputActive"]:
            print("Aufnahme beendet.")
            break
        rendu, encod = pertes(obs.requete("GetStats"))
        rendu, encod = rendu - rendu0, encod - encod0
        alerte = "  ← verlorene Frames" if rendu or encod else ""
        print(f"{etat['outputTimecode'][:8]}  Rendern {rendu}"
              f"  Kodierung {encod}{alerte}", flush=True)
        time.sleep(PAS)
