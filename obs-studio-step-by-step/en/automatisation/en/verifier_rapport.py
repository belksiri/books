# SPDX-License-Identifier: MIT
"""Check the Project 9 report and, if it is given, the video.

Usage: python verifier_rapport.py rapport.json [video]
No dependency: the structure is checked field by field; the duration of
the video is read by ffprobe if it is installed (otherwise that check is skipped).
Exit code: 0 if everything is valid, 1 otherwise.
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
        yield f"field {nom}", isinstance(r.get(nom), genre)
    yield "format prj09-rapport/1", r.get("format") == "prj09-rapport/1"
    f = r.get("fichier", "")
    yield "bare file name", f and "/" not in f and "\\" not in f
    prog = r.get("programme") or [{}]
    debuts = [e.get("debut_s", -1) for e in prog]
    yield "program in order", debuts == sorted(debuts) and debuts[0] == 0
    yield "program scenes known", all(
        e.get("scene") in r.get("scenes", []) for e in prog)
    im = r.get("images", {})
    yield "frame counters", all(
        isinstance(im.get(k), int) and im[k] >= 0 for k in IMAGES)
    yield "positive duration", (r.get("duree_s") or 0) > 0
    if video:
        yield "video named as in the report", Path(video).name == f
        if shutil.which("ffprobe"):
            d = float(subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "csv=p=0", str(video)],
                capture_output=True, text=True).stdout or 0)
            ecart = abs(d - r.get("duree_s", 0))
            yield f"video duration {d:.2f} s (difference {ecart:.2f} s)", ecart <= 1.5


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    r = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ok = True
    for libelle, conforme in controles(r, sys.argv[2] if len(sys.argv) > 2 else None):
        print("VALID   " if conforme else "MISMATCH", libelle)
        ok = ok and bool(conforme)
    print("Report", "valid." if ok else "NOT valid.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
