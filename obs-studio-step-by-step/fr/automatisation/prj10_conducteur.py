# SPDX-License-Identifier: MIT
"""Projet 10 (facultatif) : dérouler une émission d'après un conducteur.

Usage : python prj10_conducteur.py conducteur-emission.fr.json
                                   [rapport.json] [--diffuser]

Pour chaque étape : choisir la transition, mettre la scène au programme,
attendre sa durée. L'enregistrement (et, avec --diffuser, le direct vers
le service réglé dans OBS) commence avant la première étape et s'arrête
après la dernière, même en cas d'erreur ou de Ctrl+C.
"""
import json
import sys
import time
from pathlib import Path

from commun import connecter


def verifier(obs, c):
    scenes = {s["sceneName"] for s in obs.requete("GetSceneList")["scenes"]}
    trans = {t["transitionName"]
             for t in obs.requete("GetSceneTransitionList")["transitions"]}
    manque = [e["scene"] for e in c["etapes"] if e["scene"] not in scenes]
    manque += [e["transition"] for e in c["etapes"]
               if e["transition"] not in trans]
    if manque:
        sys.exit(f"Absent de la collection : {', '.join(sorted(set(manque)))}")


def sorties(obs, diffuser, demarrer):
    req = "Start" if demarrer else "Stop"
    for nom, actif in (("Record", True), ("Stream", diffuser)):
        etat = obs.requete(f"Get{nom}Status")["outputActive"]
        if actif and etat != demarrer:
            obs.requete(req + nom)


def actif(obs, nom, attente=3.0):
    """Vrai si la sortie est active (OBS peut accepter StartRecord puis
    s'arrêter aussitôt, par exemple si le dossier d'enregistrement manque)."""
    fin = time.monotonic() + attente
    while time.monotonic() < fin:
        if obs.requete(f"Get{nom}Status")["outputActive"]:
            return True
        time.sleep(0.25)
    return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    diffuser = "--diffuser" in sys.argv
    c = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    sortie = Path(args[1] if len(args) > 1 else "rapport-emission.json")
    deroule = []
    with connecter() as obs:
        verifier(obs, c)
        obs.requete("SetCurrentSceneTransition",
                    transitionName=c["etapes"][0]["transition"])
        obs.requete("SetCurrentProgramScene",
                    sceneName=c["etapes"][0]["scene"])
        avant = obs.requete("GetStats")
        sorties(obs, diffuser, True)
        t0 = time.monotonic()
        try:
            if not actif(obs, "Record"):
                sys.exit("L'enregistrement n'a pas démarré. Vérifiez le "
                         "dossier d'enregistrement (Paramètres › Sortie), "
                         "puis le journal d'OBS.")
            if diffuser and not actif(obs, "Stream"):
                sys.exit("Le direct n'a pas démarré. Vérifiez Paramètres › "
                         "Stream (flux), puis le journal d'OBS.")
            for i, e in enumerate(c["etapes"]):
                if i and not actif(obs, "Record", 0.5):
                    sys.exit("L'enregistrement s'est arrêté : voyez le "
                             "journal d'OBS (Aide › Fichiers journaux).")
                if i:
                    obs.requete("SetCurrentSceneTransition",
                                transitionName=e["transition"])
                    obs.requete("SetCurrentProgramScene",
                                sceneName=e["scene"])
                debut = round(time.monotonic() - t0, 1)
                deroule.append({"scene": e["scene"], "debut_s": debut})
                print(f"{debut:6.1f} s  {e['scene']}", flush=True)
                time.sleep(e["duree_s"])
        finally:
            sorties(obs, diffuser, False)
        duree = round(time.monotonic() - t0, 1)
        time.sleep(2)
        apres = obs.requete("GetStats")
    rapport = {"format": "prj10-deroule/1", "collection": c["collection"],
               "deroule": deroule, "duree_s": duree, "diffusion": diffuser,
               "images": {k: apres[k] - avant[k] for k in (
                   "renderSkippedFrames", "renderTotalFrames",
                   "outputSkippedFrames", "outputTotalFrames")}}
    sortie.write_text(json.dumps(rapport, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    print(f"Fin : {duree:g} s. Déroulé : {sortie}")


if __name__ == "__main__":
    main()
