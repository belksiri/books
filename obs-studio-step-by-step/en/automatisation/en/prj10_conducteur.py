# SPDX-License-Identifier: MIT
"""Project 10 (optional): run a show from a run sheet.

Usage (from the automatisation/en folder): python prj10_conducteur.py ../conducteur-emission.en.json
                                  [rapport.json] [--diffuser]

For each step: choose the transition, put the scene on program,
wait for its duration. The recording (and, with --diffuser, the live
stream to the service set in OBS) starts before the first step and
stops after the last one, even after an error or Ctrl+C.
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
        sys.exit(f"Missing from the collection: {', '.join(sorted(set(manque)))}")


def sorties(obs, diffuser, demarrer):
    req = "Start" if demarrer else "Stop"
    for nom, actif in (("Record", True), ("Stream", diffuser)):
        etat = obs.requete(f"Get{nom}Status")["outputActive"]
        if actif and etat != demarrer:
            obs.requete(req + nom)


def actif(obs, nom, attente=3.0):
    """True if the output is active (OBS can accept StartRecord and then
    stop at once, for example if the recording folder is missing)."""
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
                sys.exit("The recording did not start. Check the "
                         "recording folder (Settings › Output), "
                         "then the OBS log.")
            if diffuser and not actif(obs, "Stream"):
                sys.exit("The live stream did not start. Check "
                         "Settings › Stream, then the OBS log.")
            for i, e in enumerate(c["etapes"]):
                if i and not actif(obs, "Record", 0.5):
                    sys.exit("The recording stopped: see the "
                             "OBS log (Help › Log Files).")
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
    print(f"End: {duree:g} s. Rundown: {sortie}")


if __name__ == "__main__":
    main()
