# SPDX-License-Identifier: MIT
"""Projekt 10 (optional): eine Sendung nach einem Ablaufplan abspielen.

Aufruf (im Ordner automatisation/de): python prj10_conducteur.py ../conducteur-emission.de.json
                                   [rapport.json] [--diffuser]

Für jeden Schritt: den Übergang wählen, die Szene ins Programm nehmen,
ihre Dauer abwarten. Die Aufnahme (und mit --diffuser der Livestream zum
in OBS eingestellten Dienst) beginnt vor dem ersten Schritt und endet
nach dem letzten, auch bei einem Fehler oder bei Ctrl+C.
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
        sys.exit(f"Fehlt in der Sammlung: {', '.join(sorted(set(manque)))}")


def sorties(obs, diffuser, demarrer):
    req = "Start" if demarrer else "Stop"
    for nom, actif in (("Record", True), ("Stream", diffuser)):
        etat = obs.requete(f"Get{nom}Status")["outputActive"]
        if actif and etat != demarrer:
            obs.requete(req + nom)


def actif(obs, nom, attente=3.0):
    """Wahr, wenn die Ausgabe aktiv ist (OBS kann StartRecord annehmen
    und gleich anhalten, etwa wenn der Aufnahmeordner fehlt)."""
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
                sys.exit("Die Aufnahme hat nicht begonnen. Prüfen Sie den "
                         "Aufnahmeordner (Einstellungen › Ausgabe), "
                         "dann das OBS-Log.")
            if diffuser and not actif(obs, "Stream"):
                sys.exit("Der Livestream hat nicht begonnen. Prüfen Sie "
                         "Einstellungen › Stream, dann das OBS-Log.")
            for i, e in enumerate(c["etapes"]):
                if i and not actif(obs, "Record", 0.5):
                    sys.exit("Die Aufnahme wurde beendet: Sehen Sie im "
                             "OBS-Log nach (Hilfe › Logdateien).")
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
    print(f"Ende: {duree:g} s. Ablauf: {sortie}")


if __name__ == "__main__":
    main()
