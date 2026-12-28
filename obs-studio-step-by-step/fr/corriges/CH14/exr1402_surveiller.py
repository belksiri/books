# SPDX-License-Identifier: MIT
"""Corrigé : surveiller un enregistrement toutes les 5 secondes."""
import time

from commun import connecter

PAS = 5  # secondes entre deux relevés


def pertes(s):
    return s["renderSkippedFrames"], s["outputSkippedFrames"]


with connecter() as obs:
    if not obs.requete("GetRecordStatus")["outputActive"]:
        raise SystemExit("Aucun enregistrement en cours.")
    rendu0, encod0 = pertes(obs.requete("GetStats"))
    while True:
        etat = obs.requete("GetRecordStatus")
        if not etat["outputActive"]:
            print("Enregistrement arrêté.")
            break
        rendu, encod = pertes(obs.requete("GetStats"))
        rendu, encod = rendu - rendu0, encod - encod0
        alerte = "  ← images perdues" if rendu or encod else ""
        print(f"{etat['outputTimecode'][:8]}  rendu {rendu}"
              f"  encodage {encod}{alerte}", flush=True)
        time.sleep(PAS)
