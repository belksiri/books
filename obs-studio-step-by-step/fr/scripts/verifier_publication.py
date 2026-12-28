#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérificateur avant publication (chapitre 11, projet 3) — OBS Studio, pas à pas.

Contrôle automatique d'une vidéo terminée, avant sa mise en ligne (que ce script ne fait pas) :
  - format : conteneur, codecs, résolution, images par seconde, durée ;
  - images noires de plus de 0,5 s (filtre blackdetect de FFmpeg) ;
  - silences de plus de 5 s (filtre silencedetect, seuil −50 dB) ;
  - marqueurs de chapitre posés pendant l'enregistrement (ffprobe -show_chapters ; le chapitre ouvert à 0 s et
    le chapitre de fin lu par ffprobe ne comptent pas).
Ce que ce script ne voit pas : les données personnelles à l'image, la lisibilité, la justesse du commentaire.
Ces points restent à contrôler à l'œil et à l'oreille (liste de contrôle du chapitre 11).

Prérequis : Python 3.9 ou plus récent ; FFmpeg (« ffmpeg » et « ffprobe ») dans le terminal.
Usage :
  python3 verifier_publication.py FICHIER [--duree 150 210] [--chapitres-min 5] [--noir-max 0.5] [--silence-max 5]
Résultat : un tableau, puis « RÉUSSI » (code 0) ou « À REVOIR » (code 1).
Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE. La sortie --json ne change pas.
"""
from __future__ import annotations

import argparse, json, os, re, shutil, subprocess, sys
from fractions import Fraction
from pathlib import Path

RESOLUTIONS = {(1920, 1080), (1280, 720), (2560, 1440), (3840, 2160)}

# Messages affichés, par langue. La sortie --json reste en français (format stable), quelle que soit la langue.
MESSAGES = {
    "fr": {"description": "Vérifie une vidéo avant sa publication.",
           "aide_duree": "durée acceptée, en secondes", "aide_chapitres": "nombre minimal de marqueurs de chapitre",
           "aide_noir": "durée maximale d'une image noire, en secondes",
           "aide_silence": "durée maximale d'un silence, en secondes", "aide_json": "résultat en JSON",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg introuvable : installez-le, puis relancez.",
           "conteneur": "Conteneur", "video": "Vidéo", "aucune": "aucune", "ips": "Images par seconde",
           "audio": "Audio", "canaux": "can.", "aucun": "aucun", "duree": "Durée",
           "noirs": "Images noires > {} s", "silences": "Silences > {} s", "marqueurs": "Marqueurs posés",
           "oui": "OK ", "non": "NON", "dp": " : ", "ok": "RÉUSSI", "ko": "À REVOIR"},
    "en": {"description": "Checks a video before it is published.",
           "aide_duree": "accepted duration, in seconds", "aide_chapitres": "minimum number of chapter markers",
           "aide_noir": "maximum duration of a black frame, in seconds",
           "aide_silence": "maximum duration of a silence, in seconds", "aide_json": "result as JSON",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "ffmpeg": "FFmpeg not found: install it, then run the script again.",
           "conteneur": "Container", "video": "Video", "aucune": "none", "ips": "Frames per second",
           "audio": "Audio", "canaux": "ch.", "aucun": "none", "duree": "Duration",
           "noirs": "Black frames > {} s", "silences": "Silences > {} s", "marqueurs": "Markers added",
           "oui": "OK ", "non": "NO ", "dp": ": ", "ok": "PASSED", "ko": "NEEDS REVIEW"},
    "de": {"description": "Prüft ein Video vor der Veröffentlichung.",
           "aide_duree": "zulässige Dauer in Sekunden", "aide_chapitres": "Mindestanzahl an Kapitelmarkierungen",
           "aide_noir": "Höchstdauer eines schwarzen Bildes in Sekunden",
           "aide_silence": "Höchstdauer einer Stille in Sekunden", "aide_json": "Ergebnis als JSON",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg nicht gefunden: Installieren Sie es und starten Sie das Skript erneut.",
           "conteneur": "Container", "video": "Video", "aucune": "keine", "ips": "Bilder pro Sekunde",
           "audio": "Audio", "canaux": "Kan.", "aucun": "keins", "duree": "Dauer",
           "noirs": "Schwarzbilder > {} s", "silences": "Stille > {} s", "marqueurs": "Gesetzte Markierungen",
           "oui": "OK  ", "non": "NEIN", "dp": ": ", "ok": "BESTANDEN", "ko": "PRÜFEN"},
}

LANGUES = ("fr", "en", "de")


def langue_messages() -> str:
    """Langue des messages : option --langue fr|en|de, sinon variable OBS_PAS_A_PAS_LANGUE, sinon fr."""
    args = sys.argv[1:]
    for i, x in enumerate(args):
        if x.startswith("--langue="):
            return x.split("=", 1)[1] if x.split("=", 1)[1] in LANGUES else "fr"
        if x == "--langue" and i + 1 < len(args):
            return args[i + 1] if args[i + 1] in LANGUES else "fr"
    lg = os.environ.get("OBS_PAS_A_PAS_LANGUE", "").strip().lower()[:2]
    return lg if lg in LANGUES else "fr"


def sonder(f: Path) -> dict:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-show_chapters", "-of", "json", str(f)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def detecter(f: Path, noir: float, silence: float) -> tuple[list, list]:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f),
                        "-vf", f"blackdetect=d={noir}:pic_th=0.98", "-af", f"silencedetect=n=-50dB:d={silence}", "-f", "null", "-"],
                       capture_output=True, text=True)
    noirs = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)]
    debuts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fins = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return noirs, list(zip(debuts, fins + [None] * (len(debuts) - len(fins))))


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("fichier", type=Path)
    ap.add_argument("--duree", nargs=2, type=float, metavar=("MIN", "MAX"), default=(150, 210), help=T["aide_duree"])
    ap.add_argument("--chapitres-min", type=int, default=0, help=T["aide_chapitres"])
    ap.add_argument("--noir-max", type=float, default=0.5, help=T["aide_noir"])
    ap.add_argument("--silence-max", type=float, default=5.0, help=T["aide_silence"])
    ap.add_argument("--json", action="store_true", help=T["aide_json"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    if not (shutil.which("ffprobe") and shutil.which("ffmpeg")):
        print(T["ffmpeg"]); return 2
    if a.json:
        T = MESSAGES["fr"]  # le JSON garde ses valeurs françaises
    d = sonder(a.fichier)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    au = [s for s in d["streams"] if s["codec_type"] == "audio"]
    duree = float(d["format"].get("duration", 0))
    noirs, silences = detecter(a.fichier, a.noir_max, a.silence_max)
    ips = float(Fraction(v["avg_frame_rate"])) if v and v.get("avg_frame_rate", "0/0") != "0/0" else 0
    ext = a.fichier.suffix.lower()
    chap = d.get("chapters", [])
    # marqueurs posés pendant l'enregistrement : ni le chapitre que l'enregistrement ouvre à 0 s (« Démarrer »),
    # ni le dernier chapitre que ffprobe lit en fin de fichier (« Dummy ») — constatés avec OBS 33.0.3 (essai T11-C01)
    poses = [c for c in chap if 0.05 < float(c["start_time"]) < duree - 0.05]
    lignes = [
        (T["conteneur"], ext, ext in (".mp4", ".mov")),
        (T["video"], f"{v['codec_name']} {v['width']}×{v['height']}" if v else T["aucune"],
         bool(v) and v["codec_name"] in ("h264", "hevc") and (v["width"], v["height"]) in RESOLUTIONS),
        (T["ips"], f"{ips:.2f}", 23.9 <= ips <= 60.1),
        (T["audio"], ", ".join(f"{s['codec_name']} {s.get('channels', '?')} {T['canaux']}" for s in au) or T["aucun"], bool(au) and au[0]["codec_name"] == "aac"),
        (T["duree"], f"{duree:.1f} s", a.duree[0] <= duree <= a.duree[1]),
        (T["noirs"].format(a.noir_max), str(len(noirs)) + ("" if not noirs else T["dp"] + ", ".join(f"{x:.1f}–{y:.1f} s" for x, y in noirs)), not noirs),
        (T["silences"].format(a.silence_max), str(len(silences)) + ("" if not silences else T["dp"] + ", ".join(f"{x:.1f} s" for x, _ in silences)), not silences),
        (T["marqueurs"], str(len(poses)) + "".join(
            f"\n    {float(c['start_time']):7.1f} s  {c.get('tags', {}).get('title', '')}" for c in poses),
         len(poses) >= a.chapitres_min),
    ]
    ok = all(x[2] for x in lignes)
    if a.json:
        print(json.dumps({"fichier": a.fichier.name, "lignes": [{"controle": n, "valeur": val, "conforme": c} for n, val, c in lignes],
                          "noirs": noirs, "silences": silences, "chapitres": d.get("chapters", []), "verdict": "RÉUSSI" if ok else "À REVOIR"},
                         ensure_ascii=False, indent=1))
    else:
        for n, val, c in lignes:
            print(f"{T['oui'] if c else T['non']}  {n:28} {val}")
        print(T["ok"] if ok else T["ko"])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
