# SPDX-License-Identifier: MIT
"""Enregistrer pendant N secondes : ex05_enregistrer.py 10"""
import sys
import time

from commun import connecter

duree = float(sys.argv[1]) if len(sys.argv) > 1 else 10
with connecter() as obs:
    if obs.requete("GetRecordStatus")["outputActive"]:
        sys.exit("Un enregistrement est déjà en cours.")
    obs.requete("StartRecord")
    print(f"Enregistrement pendant {duree:g} s…")
    time.sleep(duree)
    fichier = obs.requete("StopRecord")["outputPath"]
    print("Fichier :", fichier)
