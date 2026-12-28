# SPDX-License-Identifier: MIT
"""Den Bericht von Projekt 9 und, falls angegeben, das Video prüfen.

Aufruf: python verifier_rapport.py rapport.json [video]
Ohne Abhängigkeit: Die Struktur wird Feld für Feld geprüft; die Dauer des
Videos liest ffprobe, falls installiert (sonst entfällt diese Prüfung).
Exit-Code: 0, wenn alles in Ordnung ist, sonst 1.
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
        yield f"Feld {nom}", isinstance(r.get(nom), genre)
    yield "Format prj09-rapport/1", r.get("format") == "prj09-rapport/1"
    f = r.get("fichier", "")
    yield "Dateiname ohne Pfad", f and "/" not in f and "\\" not in f
    prog = r.get("programme") or [{}]
    debuts = [e.get("debut_s", -1) for e in prog]
    yield "Programm in der Reihenfolge", debuts == sorted(debuts) and debuts[0] == 0
    yield "Szenen des Programms bekannt", all(
        e.get("scene") in r.get("scenes", []) for e in prog)
    im = r.get("images", {})
    yield "Bildzähler", all(
        isinstance(im.get(k), int) and im[k] >= 0 for k in IMAGES)
    yield "positive Dauer", (r.get("duree_s") or 0) > 0
    if video:
        yield "Video wie im Bericht benannt", Path(video).name == f
        if shutil.which("ffprobe"):
            d = float(subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "csv=p=0", str(video)],
                capture_output=True, text=True).stdout or 0)
            ecart = abs(d - r.get("duree_s", 0))
            yield f"Dauer des Videos {d:.2f} s (Abweichung {ecart:.2f} s)", ecart <= 1.5


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    r = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ok = True
    for libelle, conforme in controles(r, sys.argv[2] if len(sys.argv) > 2 else None):
        print("OK      " if conforme else "ABWEICHT", libelle)
        ok = ok and bool(conforme)
    print("Bericht", "in Ordnung." if ok else "NICHT in Ordnung.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
