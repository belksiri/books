# SPDX-License-Identifier: MIT
"""N Sekunden lang aufnehmen: ex05_enregistrer.py 10"""
import sys
import time

from commun import connecter

duree = float(sys.argv[1]) if len(sys.argv) > 1 else 10
with connecter() as obs:
    if obs.requete("GetRecordStatus")["outputActive"]:
        sys.exit("Es läuft bereits eine Aufnahme.")
    obs.requete("StartRecord")
    print(f"Aufnahme für {duree:g} s …")
    time.sleep(duree)
    fichier = obs.requete("StopRecord")["outputPath"]
    print("Datei:", fichier)
