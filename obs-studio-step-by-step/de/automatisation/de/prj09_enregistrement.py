# SPDX-License-Identifier: MIT
"""Projekt 9 (zu ergänzen): eine automatisierte Aufnahme mit Bericht.

Aufruf (im Ordner automatisation/de): python prj09_enregistrement.py ../conducteur.de.json [rapport.json]

Der Ablaufplan (JSON) nennt die erwartete Sammlung, die Begrüßungsszene
und ihren Countdown-Text, dann den Plan: Szenen und Dauern.
Der Bericht behält nur den NAMEN der aufgenommenen Datei, nie den Pfad.
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from commun import connecter


def verifier(obs, c):
    """Erwartete Sammlung und Szenen; keine laufende Aufnahme."""
    coll = obs.requete("GetSceneCollectionList")
    if coll["currentSceneCollectionName"] != c["collection"]:
        sys.exit(f"Öffnen Sie zuerst die Sammlung „{c['collection']}“.")
    scenes = [s["sceneName"] for s in obs.requete("GetSceneList")["scenes"]]
    voulues = [c["accueil"]] + [e["scene"] for e in c["plan"]]
    # ZU ERGÄNZEN (1): die gewünschten Szenen, die in „scenes“ fehlen
    absentes = []
    if absentes:
        sys.exit(f"Fehlende Szenen: {', '.join(absentes)}")
    if obs.requete("GetRecordStatus")["outputActive"]:
        sys.exit("Es läuft bereits eine Aufnahme.")
    return scenes[::-1]


def attendre_sortie(obs, active, delai=10):
    fin = time.monotonic() + delai
    while time.monotonic() < fin:
        if obs.requete("GetRecordStatus")["outputActive"] == active:
            return
        time.sleep(0.1)
    sys.exit("Die Aufnahme änderte ihren Zustand nicht rechtzeitig.")


def enregistrer(obs, c):
    """Countdown auf der Begrüßung, dann der Plan; gibt das Protokoll zurück."""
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
            # ZU ERGÄNZEN (2): etape["scene"] ins Programm nehmen
            debut = round(time.monotonic() - t0, 2)
            programme.append({"scene": etape["scene"], "debut_s": debut})
            time.sleep(etape["duree_s"])
        statut = obs.requete("GetRecordStatus")
        # ZU ERGÄNZEN (3): die Aufnahme beenden; ihren Pfad behalten
        fichier = Path("?")
        duree = round(time.monotonic() - t0, 2)
        attendre_sortie(obs, False)
    except BaseException:
        # Sicherheitsnetz: Ein Fehler (oder Ctrl+C) lässt die
        # Aufnahme nie weiterlaufen.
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
    print(f"Aufgenommen: {fichier.name} ({duree:g} s)")
    print(f"Bericht:     {sortie}")


if __name__ == "__main__":
    main()
