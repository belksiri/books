#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Mesure le décalage entre l'image et le son d'une vidéo du clap du compagnon (chapitre 6, exercice 6.2).

Le clap montre un éclair blanc ; le son du clap est un bref « tic ». Le script repère l'instant de chaque éclair
(luminance de l'image) et de chaque tic (enveloppe du son), puis calcule pour chaque paire : son − image.
Résultat positif : le son arrive en retard sur l'image ; négatif : il arrive en avance.

Il faut seulement Python 3 et FFmpeg (ffmpeg et ffprobe dans le PATH) ; aucun module à installer.

Usage : python3 mesurer_decalage.py VIDEO [--piste 0] [--json] [--langue fr|en|de]
Langue des messages : --langue, sinon la variable OBS_PAS_A_PAS_LANGUE, sinon fr. La sortie --json ne change pas.
"""
from __future__ import annotations

import argparse, json, os, statistics, subprocess, sys
from array import array

TAUX = 48000

# Messages affichés, par langue (les noms d'options et la sortie --json ne changent pas).
MESSAGES = {
    "fr": {"description": "Décalage entre l'image et le son d'une vidéo du clap du compagnon.",
           "aide_piste": "piste audio à mesurer (0 = première)", "aide_json": "résultat en JSON",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "aucun": "Aucun clap reconnu : vérifiez que la vidéo montre le clap du compagnon, avec le son.",
           "retard": "{} éclairs, {} tics. Décalage médian : {:.0f} ms, le son est en retard sur l'image.",
           "avance": "{} éclairs, {} tics. Décalage médian : {:.0f} ms, le son est en avance sur l'image.",
           "reglage": "Réglage à essayer dans OBS (Propriétés audio avancées, Décalage de synchronisation) :",
           "en_retard": "le son est en retard : retardez plutôt l'image (voir le chapitre 6)"},
    "en": {"description": "Offset between picture and sound in a video of the companion clap.",
           "aide_piste": "audio track to measure (0 = first)", "aide_json": "result as JSON",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "aucun": "No clap recognized: check that the video shows the companion clap, with its sound.",
           "retard": "{} flashes, {} ticks. Median offset: {:.0f} ms, the sound is behind the picture.",
           "avance": "{} flashes, {} ticks. Median offset: {:.0f} ms, the sound is ahead of the picture.",
           "reglage": "Setting to try in OBS (Advanced Audio Properties, Sync Offset):",
           "en_retard": "the sound is late: delay the picture instead (see chapter 6)"},
    "de": {"description": "Versatz zwischen Bild und Ton in einem Video der Klappe aus dem Begleitmaterial.",
           "aide_piste": "zu messende Audiospur (0 = erste)", "aide_json": "Ergebnis als JSON",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "aucun": "Keine Klappe erkannt: Prüfen Sie, ob das Video die Klappe aus dem Begleitmaterial mit Ton zeigt.",
           "retard": "{} Blitze, {} Ticks. Medianer Versatz: {:.0f} ms, der Ton läuft dem Bild hinterher.",
           "avance": "{} Blitze, {} Ticks. Medianer Versatz: {:.0f} ms, der Ton läuft dem Bild voraus.",
           "reglage": "In OBS auszuprobierende Einstellung (Erweiterte Audioeigenschaften, Synchronisationsausgleich):",
           "en_retard": "der Ton ist verspätet: Verzögern Sie stattdessen das Bild (siehe Kapitel 6)"},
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


def instants_eclairs(video: str) -> list[float]:
    """Instants (s) où l'image devient très claire (front montant), d'après les horodatages de chaque image."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time",
                        "-of", "csv=p=0", "-f", "lavfi", f"movie='{video}',scale=32:18,format=gray,signalstats,"
                        "metadata=print:key=lavfi.signalstats.YAVG:file=-"], capture_output=True, text=True)
    lignes = r.stdout.splitlines()
    t, res, clair = None, [], False
    for l in lignes:
        if l.startswith("frame:"):
            t = float(l.split("pts_time:")[1])
        elif "YAVG=" in l and t is not None:
            y = float(l.split("=")[1])
            if y > 180 and not clair:
                res.append(t)
            clair = y > 180
    return res


def instants_tics(video: str, piste: int = 0) -> list[float]:
    """Instants (s) où le son dépasse brusquement un seuil (front montant, au moins 0,5 s entre deux tics)."""
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-map", f"0:a:{piste}", "-ac", "1", "-ar", str(TAUX),
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = array("h"); a.frombytes(pcm)
    bloc = TAUX // 2000                                   # 0,5 ms
    env = [max(abs(x) for x in a[i:i + bloc]) for i in range(0, len(a) - bloc, bloc)]
    if not env:
        return []
    seuil = 0.25 * max(env)
    res, dernier = [], -1.0
    for i, v in enumerate(env):
        t = i * bloc / TAUX
        if v > seuil and t - dernier > 0.5:
            res.append(t); dernier = t
    return res


def mesurer(video: str, piste: int = 0) -> dict:
    ec, ti = instants_eclairs(video), instants_tics(video, piste)
    paires = []
    for e in ec:
        proche = min(ti, key=lambda x: abs(x - e), default=None)
        if proche is not None and abs(proche - e) < 0.9:
            paires.append(round((proche - e) * 1000, 1))
    return {"eclairs": len(ec), "tics": len(ti), "decalages_ms": paires,
            "decalage_median_ms": round(statistics.median(paires), 1) if paires else None}


def main() -> None:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"]); ap.add_argument("video")
    ap.add_argument("--piste", type=int, default=0, help=T["aide_piste"])
    ap.add_argument("--json", action="store_true", help=T["aide_json"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    r = mesurer(a.video, a.piste)
    if a.json:
        json.dump(r, sys.stdout, ensure_ascii=False); print(); return
    if r["decalage_median_ms"] is None:
        print(T["aucun"]); sys.exit(1)
    d = r["decalage_median_ms"]
    print(T["retard" if d > 0 else "avance"].format(r['eclairs'], r['tics'], abs(d)))
    print(T["reglage"], f"{-d:+.0f} ms" if d < 0 else T["en_retard"])


if __name__ == "__main__":
    main()
