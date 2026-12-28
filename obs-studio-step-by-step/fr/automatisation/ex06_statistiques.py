# SPDX-License-Identifier: MIT
"""Afficher les statistiques d'OBS (fenêtre Statistiques)."""
from commun import connecter

with connecter() as obs:
    s = obs.requete("GetStats")
    rec = obs.requete("GetRecordStatus")["outputActive"]
    print(f"Processeur        : {s['cpuUsage']:.1f} %")
    print(f"Images par seconde: {s['activeFps']:.2f}")
    print(f"Rendu (moyenne)   : {s['averageFrameRenderTime']:.2f} ms")
    print(f"Manquées (rendu)  : {s['renderSkippedFrames']}"
          f" sur {s['renderTotalFrames']}")
    print(f"Ignorées (encod.) : {s['outputSkippedFrames']}"
          f" sur {s['outputTotalFrames']}")
    print("Enregistrement    :", "actif" if rec else "inactif")
