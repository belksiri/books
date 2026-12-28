# SPDX-License-Identifier: MIT
"""Contrôler le rapport du projet 9 et, si on la donne, la vidéo.

Usage : python verifier_rapport.py rapport.json [video]
Sans dépendance : la structure est vérifiée champ par champ ; la durée de
la vidéo est lue par ffprobe s'il est installé (sinon ce contrôle est sauté).
Code de sortie : 0 si tout est conforme, 1 sinon.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

CHAMPS = {"format": str, "date": str, "obs": str, "obs_websocket": str,
          "collection": str, "scenes": list, "programme": list,
          "duree_s": (int, float), "fichier": str, "octets": int,
          "images": dict}
IMAGES = ("manquees_rendu", "rendues", "ignorees_encodage", "sorties")


def controles(r, video=None):
    for nom, genre in CHAMPS.items():
        yield f"champ {nom}", isinstance(r.get(nom), genre)
    yield "format prj09-rapport/1", r.get("format") == "prj09-rapport/1"
    f = r.get("fichier", "")
    yield "fichier sans chemin", f and "/" not in f and "\\" not in f
    prog = r.get("programme") or [{}]
    debuts = [e.get("debut_s", -1) for e in prog]
    yield "programme dans l'ordre", debuts == sorted(debuts) and debuts[0] == 0
    yield "scènes du programme connues", all(
        e.get("scene") in r.get("scenes", []) for e in prog)
    im = r.get("images", {})
    yield "compteurs d'images", all(
        isinstance(im.get(k), int) and im[k] >= 0 for k in IMAGES)
    yield "durée positive", (r.get("duree_s") or 0) > 0
    if video:
        yield "vidéo nommée comme le rapport", Path(video).name == f
        if shutil.which("ffprobe"):
            d = float(subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "csv=p=0", str(video)],
                capture_output=True, text=True).stdout or 0)
            ecart = abs(d - r.get("duree_s", 0))
            yield f"durée de la vidéo {d:.2f} s (écart {ecart:.2f} s)", ecart <= 1.5


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    r = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ok = True
    for libelle, conforme in controles(r, sys.argv[2] if len(sys.argv) > 2 else None):
        print("CONFORME" if conforme else "ÉCART   ", libelle)
        ok = ok and bool(conforme)
    print("Rapport", "conforme." if ok else "NON conforme.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
