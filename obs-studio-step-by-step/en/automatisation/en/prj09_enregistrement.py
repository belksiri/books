# SPDX-License-Identifier: MIT
"""Project 9 (to complete): an automated recording, with a report.

Usage (from the automatisation/en folder): python prj09_enregistrement.py ../conducteur.en.json [rapport.json]

The run sheet (JSON) gives the expected collection, the welcome scene
and its countdown text, then the plan: scenes and durations.
The report keeps only the NAME of the recorded file, never its path.
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from commun import connecter


def verifier(obs, c):
    """Expected collection and scenes; no recording in progress."""
    coll = obs.requete("GetSceneCollectionList")
    if coll["currentSceneCollectionName"] != c["collection"]:
        sys.exit(f"Open the collection “{c['collection']}” first.")
    scenes = [s["sceneName"] for s in obs.requete("GetSceneList")["scenes"]]
    voulues = [c["accueil"]] + [e["scene"] for e in c["plan"]]
    # TO COMPLETE (1): the list of wanted scenes missing from “scenes”
    absentes = []
    if absentes:
        sys.exit(f"Missing scenes: {', '.join(absentes)}")
    if obs.requete("GetRecordStatus")["outputActive"]:
        sys.exit("A recording is already in progress.")
    return scenes[::-1]


def attendre_sortie(obs, active, delai=10):
    fin = time.monotonic() + delai
    while time.monotonic() < fin:
        if obs.requete("GetRecordStatus")["outputActive"] == active:
            return
        time.sleep(0.1)
    sys.exit("The recording did not change state in time.")


def enregistrer(obs, c):
    """Countdown on the welcome scene, then the plan; returns the log."""
    programme = []
    avant = obs.requete("GetStats")
    obs.requete("SetCurrentProgramScene", sceneName=c["accueil"])
    obs.requete("StartRecord")
    try:
        attendre_sortie(obs, True)
        t0 = time.monotonic()
        programme.append({"scene": c["accueil"], "debut_s": 0.0})
        for n in range(c["compte"], 0, -1):
            obs.requete("SetInputSettings", inputName=c["texte_compte"],
                        inputSettings={"text": str(n)})
            time.sleep(1)
        for etape in c["plan"]:
            # TO COMPLETE (2): put etape["scene"] on program
            debut = round(time.monotonic() - t0, 2)
            programme.append({"scene": etape["scene"], "debut_s": debut})
            time.sleep(etape["duree_s"])
        statut = obs.requete("GetRecordStatus")
        # TO COMPLETE (3): stop the recording; keep its path
        fichier = Path("?")
        duree = round(time.monotonic() - t0, 2)
        attendre_sortie(obs, False)
    except BaseException:
        # Safety net: an error (or Ctrl+C) never leaves
        # the recording running.
        if obs.requete("GetRecordStatus")["outputActive"]:
            obs.requete("StopRecord")
        raise
    apres = obs.requete("GetStats")
    ecart = {k: apres[k] - avant[k] for k in (
        "renderSkippedFrames", "renderTotalFrames",
        "outputSkippedFrames", "outputTotalFrames")}
    return programme, fichier, duree, statut["outputBytes"], ecart


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    c = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sortie = Path(sys.argv[2] if len(sys.argv) > 2 else "rapport.json")
    with connecter() as obs:
        v = obs.requete("GetVersion")
        scenes = verifier(obs, c)
        programme, fichier, duree, octets, ecart = enregistrer(obs, c)
        obs.requete("SetInputSettings", inputName=c["texte_compte"],
                    inputSettings={"text": str(c["compte"])})
    rapport = {
        "format": "prj09-rapport/1",
        "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "obs": v["obsVersion"],
        "obs_websocket": v["obsWebSocketVersion"],
        "collection": c["collection"],
        "scenes": scenes,
        "programme": programme,
        "duree_s": duree,
        "fichier": fichier.name,
        "octets": octets,
        "images": {
            "manquees_rendu": ecart["renderSkippedFrames"],
            "rendues": ecart["renderTotalFrames"],
            "ignorees_encodage": ecart["outputSkippedFrames"],
            "sorties": ecart["outputTotalFrames"],
        },
    }
    sortie.write_text(json.dumps(rapport, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    print(f"Recorded: {fichier.name} ({duree:g} s)")
    print(f"Report:   {sortie}")


if __name__ == "__main__":
    main()
