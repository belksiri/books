# SPDX-License-Identifier: MIT
"""Record for N seconds: ex05_enregistrer.py 10"""
import sys
import time

from commun import connecter

duree = float(sys.argv[1]) if len(sys.argv) > 1 else 10
with connecter() as obs:
    if obs.requete("GetRecordStatus")["outputActive"]:
        sys.exit("A recording is already in progress.")
    obs.requete("StartRecord")
    print(f"Recording for {duree:g} s…")
    time.sleep(duree)
    fichier = obs.requete("StopRecord")["outputPath"]
    print("File:", fichier)
