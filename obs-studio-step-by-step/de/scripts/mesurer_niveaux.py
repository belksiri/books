#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Mesure le son d'un enregistrement (chapitres 6 et 7 : exercices 6.1 et 7.1).

Affiche, pour la première piste audio du fichier :
  - la crête (dBFS) : le niveau le plus haut atteint ; au-dessus de −6 dBFS, la voix est trop forte ;
  - la sonie intégrée (LUFS, norme EBU R128), mesurée par le filtre ebur128 de FFmpeg ;
  - le bruit de fond (dBFS) : niveau des passages les plus calmes (10e centile, fenêtres de 50 ms) ;
  - la voix (dBFS) : niveau des passages les plus forts (95e centile) et l'écart voix − fond.
Avec --crete-max, le code de retour vaut 1 si la crête dépasse la valeur donnée.

Il faut seulement Python 3 et FFmpeg (ffmpeg dans le PATH) ; aucun module à installer.

Usage : python3 mesurer_niveaux.py FICHIER [--piste 0] [--crete-max -6] [--json] [--langue fr|en|de]
Langue des messages : --langue, sinon la variable OBS_PAS_A_PAS_LANGUE, sinon fr. La sortie --json ne change pas.
"""
from __future__ import annotations

import argparse, json, os, re, subprocess, sys

# Messages affichés, par langue (les noms d'options, la sortie --json et les codes de sortie ne changent pas).
MESSAGES = {
    "fr": {"description": "Crête, sonie, bruit de fond et voix d'un enregistrement.",
           "aide_piste": "piste audio à mesurer (0 = première)",
           "aide_crete": "crête maximale admise (dBFS), par exemple -6", "aide_json": "résultat en JSON",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg n'a pas pu lire la piste {} de {}",
           "crete": "Crête : {:.1f} dBFS", "silence": "Crête : silence",
           "sonie": "Sonie intégrée : {:.1f} LUFS", "sans_sonie": "Sonie : non mesurée",
           "fond": "Bruit de fond : {:.1f} dBFS ; voix : {:.1f} dBFS ; écart : {:.1f} dB",
           "ok": "RÉUSSI : crête sous la limite", "ko": "À REPRENDRE : crête au-dessus de {} dBFS"},
    "en": {"description": "Peak, loudness, background noise and voice of a recording.",
           "aide_piste": "audio track to measure (0 = first)",
           "aide_crete": "maximum allowed peak (dBFS), for example -6", "aide_json": "result as JSON",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "ffmpeg": "FFmpeg could not read track {} of {}",
           "crete": "Peak: {:.1f} dBFS", "silence": "Peak: silence",
           "sonie": "Integrated loudness: {:.1f} LUFS", "sans_sonie": "Loudness: not measured",
           "fond": "Background noise: {:.1f} dBFS; voice: {:.1f} dBFS; difference: {:.1f} dB",
           "ok": "PASSED: peak below the limit", "ko": "NEEDS REVIEW: peak above {} dBFS"},
    "de": {"description": "Spitzenpegel, Lautheit, Grundrauschen und Stimme einer Aufnahme.",
           "aide_piste": "zu messende Audiospur (0 = erste)",
           "aide_crete": "höchster zulässiger Spitzenpegel (dBFS), zum Beispiel -6", "aide_json": "Ergebnis als JSON",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg konnte Spur {} von {} nicht lesen",
           "crete": "Spitzenpegel: {:.1f} dBFS", "silence": "Spitzenpegel: Stille",
           "sonie": "Integrierte Lautheit: {:.1f} LUFS", "sans_sonie": "Lautheit: nicht gemessen",
           "fond": "Grundrauschen: {:.1f} dBFS; Stimme: {:.1f} dBFS; Abstand: {:.1f} dB",
           "ok": "BESTANDEN: Spitzenpegel unter dem Grenzwert", "ko": "PRÜFEN: Spitzenpegel über {} dBFS"},
}
T = MESSAGES["fr"]  # remplacé dans main() selon la langue demandée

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



def _ffmpeg(fichier: str, piste: int, filtre: str) -> str:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", fichier, "-map", f"0:a:{piste}", "-af", filtre, "-f", "null", "-"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(T["ffmpeg"].format(piste, fichier))
    return r.stderr + r.stdout


def _centile(v: list[float], p: float) -> float:
    s = sorted(v)
    return round(s[min(len(s) - 1, int(p / 100 * len(s)))], 1)


def mesurer(fichier: str, piste: int = 0) -> dict:
    t = _ffmpeg(fichier, piste, "astats=measure_perchannel=none,ebur128=framelog=quiet")
    glob = t.split("Overall")[-1]
    crete = re.findall(r"Peak level dB: (-?[\d.]+|-inf)", glob)
    sonie = re.findall(r"I:\s+(-?[\d.]+) LUFS", t.split("Summary:")[-1])
    court = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", fichier, "-map", f"0:a:{piste}", "-af",
                            "aresample=48000,asetnsamples=n=2400:p=0,astats=metadata=1:reset=1:measure_perchannel=none:"
                            "measure_overall=RMS_level,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-",
                            "-f", "null", "-"], capture_output=True, text=True).stdout
    rms = [-150.0 if x == "-inf" else max(float(x), -150.0) for x in re.findall(r"RMS_level=(-?[\d.]+|-inf)", court)]
    rms = rms[10:-4] or rms
    res = {"fichier": fichier, "piste": piste,
           "crete_dbfs": float(crete[-1]) if crete and crete[-1] != "-inf" else None,
           "sonie_lufs": float(sonie[-1]) if sonie else None,
           "fond_dbfs": _centile(rms, 10) if rms else None, "voix_dbfs": _centile(rms, 95) if rms else None}
    if res["fond_dbfs"] is not None:
        res["ecart_voix_fond_db"] = round(res["voix_dbfs"] - res["fond_dbfs"], 1)
    return res


def main() -> int:
    global T
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("fichier"); ap.add_argument("--piste", type=int, default=0, help=T["aide_piste"])
    ap.add_argument("--crete-max", type=float, help=T["aide_crete"])
    ap.add_argument("--json", action="store_true", help=T["aide_json"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    r = mesurer(a.fichier, a.piste)
    ok = a.crete_max is None or (r["crete_dbfs"] is not None and r["crete_dbfs"] <= a.crete_max)
    if a.json:
        print(json.dumps(dict(r, conforme=ok), ensure_ascii=False, indent=1))
    else:
        print(T["crete"].format(r['crete_dbfs']) if r["crete_dbfs"] is not None else T["silence"])
        print(T["sonie"].format(r['sonie_lufs']) if r["sonie_lufs"] is not None else T["sans_sonie"])
        if r["fond_dbfs"] is not None:
            print(T["fond"].format(r['fond_dbfs'], r['voix_dbfs'], r['ecart_voix_fond_db']))
        if a.crete_max is not None:
            print(T["ok"] if ok else T["ko"].format(a.crete_max))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
