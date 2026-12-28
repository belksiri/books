# SPDX-License-Identifier: MIT
"""Projet 9 (à compléter) : un enregistrement automatisé, avec un rapport.

Usage : python prj09_enregistrement.py conducteur.fr.json [rapport.json]

Le conducteur (JSON) donne la collection attendue, la scène d'accueil
et son texte de compte à rebours, puis le plan : scènes et durées.
Le rapport ne garde que le NOM du fichier enregistré, jamais son chemin.
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from commun import connecter


def verifier(obs, c):
    """Collection et scènes attendues ; aucun enregistrement en cours."""
    coll = obs.requete("GetSceneCollectionList")
    if coll["currentSceneCollectionName"] != c["collection"]:
        sys.exit(f"Ouvrez d'abord la collection « {c['collection']} ».")
    scenes = [s["sceneName"] for s in obs.requete("GetSceneList")["scenes"]]
    voulues = [c["accueil"]] + [e["scene"] for e in c["plan"]]
    # À COMPLÉTER (1) : la liste des scènes voulues absentes de « scenes »
    absentes = []
    if absentes:
        sys.exit(f"Scènes absentes : {', '.join(absentes)}")
    if obs.requete("GetRecordStatus")["outputActive"]:
        sys.exit("Un enregistrement est déjà en cours.")
    return scenes[::-1]


def attendre_sortie(obs, active, delai=10):
    fin = time.monotonic() + delai
    while time.monotonic() < fin:
        if obs.requete("GetRecordStatus")["outputActive"] == active:
            return
        time.sleep(0.1)
    sys.exit("L'enregistrement n'a pas changé d'état à temps.")


def enregistrer(obs, c):
    """Compte à rebours sur l'accueil, puis le plan ; renvoie le relevé."""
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
            # À COMPLÉTER (2) : mettre etape["scene"] au programme
            debut = round(time.monotonic() - t0, 2)
            programme.append({"scene": etape["scene"], "debut_s": debut})
            time.sleep(etape["duree_s"])
        statut = obs.requete("GetRecordStatus")
        # À COMPLÉTER (3) : arrêter l'enregistrement ; garder son chemin
        fichier = Path("?")
        duree = round(time.monotonic() - t0, 2)
        attendre_sortie(obs, False)
    except BaseException:
        # Filet de sécurité : une erreur (ou Ctrl+C) ne laisse jamais
        # l'enregistrement tourner.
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
    print(f"Enregistré : {fichier.name} ({duree:g} s)")
    print(f"Rapport    : {sortie}")


if __name__ == "__main__":
    main()
