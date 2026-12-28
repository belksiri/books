#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérificateur de l'émission du projet 10 (chapitre 16) — OBS Studio, pas à pas.

Regroupe les contrôles des projets précédents sur l'enregistrement de l'émission :
  A. fichier (comme verifier_enregistrement.py) : vidéo lisible, 1920 × 1080, environ 30 i/s, durée de 8 à 10 min ;
  B. pistes (comme verifier_pistes.py, étendu à quatre pistes) : piste 1 = mixage, 2 = présentatrice, 3 = invité,
     4 = musique ; chaque piste est audible quelque part ; les pistes 2, 3 et 4 sont distinctes (elles ne parlent pas
     en même temps : enveloppes peu corrélées) ;
  C. déroulé (facultatif, rapport de prj10_conducteur.py) : les six scènes dans l'ordre, images perdues < 0,5 %.
Le direct (projet 8) se vérifie pendant l'émission, avec verifier_direct.py.
Chaque contrôle réussi rapporte les points indiqués dans la grille du chapitre 16 (8 points sur 20 sont automatisés).

Prérequis : Python 3.9 ou plus récent ; FFmpeg (« ffmpeg » et « ffprobe ») dans le terminal.
Usage :   python3 verifier_emission.py EMISSION.mov [--deroule rapport-emission.json] [--scenes S1 S2 …]
Résultat : un tableau, puis « RÉUSSI » (code 0) ou « À REVOIR » (code 1).
Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE.
"""
from __future__ import annotations

import argparse, json, math, os, re, shutil, subprocess, sys
from pathlib import Path

# Messages affichés, par langue (les noms d'options et les codes de sortie ne changent pas).
MESSAGES = {
    "fr": {"description": "Vérifie l'enregistrement de l'émission du projet 10.",
           "aide_deroule": "rapport de prj10_conducteur.py",
           "aide_scenes": "ordre attendu des scènes (sinon celui du rapport, contrôlé à 6 étapes)",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg introuvable : installez-le (chapitre 8).", "illisible": "Fichier illisible : {}",
           "A1": "A1 vidéo lisible", "aucune": "aucune", "A2": "A2 définition 1920x1080",
           "A3": "A3 images par seconde ≈ 30", "A4": "A4 durée de 8 à 10 min", "B1": "B1 quatre pistes audio",
           "pistes": "{} piste(s)", "B2": "B2 chaque piste audible", "B3": "B3 pistes 2, 3, 4 distinctes",
           "sep": " ; ", "C1": "C1 déroulé dans l'ordre", "C2": "C2 images perdues < 0,5 %",
           "pt": "  (+{} pt)", "points": "Points automatiques : {} sur {}",
           "oui": "OK ", "non": "NON", "ok": "RÉUSSI", "ko": "À REVOIR"},
    "en": {"description": "Checks the recording of the Project 10 show.",
           "aide_deroule": "report written by prj10_conducteur.py",
           "aide_scenes": "expected order of the scenes (otherwise the report's order, checked for 6 steps)",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "ffmpeg": "FFmpeg not found: install it (chapter 8).", "illisible": "Unreadable file: {}",
           "A1": "A1 video readable", "aucune": "none", "A2": "A2 resolution 1920x1080",
           "A3": "A3 frames per second ≈ 30", "A4": "A4 duration 8 to 10 min", "B1": "B1 four audio tracks",
           "pistes": "{} track(s)", "B2": "B2 every track audible", "B3": "B3 tracks 2, 3, 4 distinct",
           "sep": "; ", "C1": "C1 rundown in order", "C2": "C2 lost frames < 0.5 %",
           "pt": "  (+{} pt)", "points": "Automatic points: {} of {}",
           "oui": "OK ", "non": "NO ", "ok": "PASSED", "ko": "NEEDS REVIEW"},
    "de": {"description": "Prüft die Aufnahme der Sendung aus Projekt 10.",
           "aide_deroule": "Bericht von prj10_conducteur.py",
           "aide_scenes": "erwartete Reihenfolge der Szenen (sonst die des Berichts, geprüft auf 6 Schritte)",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg nicht gefunden: Installieren Sie es (Kapitel 8).", "illisible": "Datei nicht lesbar: {}",
           "A1": "A1 Video lesbar", "aucune": "keine", "A2": "A2 Auflösung 1920x1080",
           "A3": "A3 Bilder pro Sekunde ≈ 30", "A4": "A4 Dauer 8 bis 10 min", "B1": "B1 vier Audiospuren",
           "pistes": "{} Spur(en)", "B2": "B2 jede Spur hörbar", "B3": "B3 Spuren 2, 3, 4 verschieden",
           "sep": "; ", "C1": "C1 Ablauf in der Reihenfolge", "C2": "C2 verlorene Frames < 0,5 %",
           "pt": "  (+{} Pkt.)", "points": "Automatische Punkte: {} von {}",
           "oui": "OK  ", "non": "NEIN", "ok": "BESTANDEN", "ko": "PRÜFEN"},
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
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration:stream=index,codec_type,codec_name,width,height,avg_frame_rate",
                        "-of", "json", str(f)], capture_output=True, text=True)
    return json.loads(r.stdout or "{}")


def enveloppe(f: Path, piste: int) -> list[float]:
    """Niveau RMS (dBFS) de chaque seconde de la piste audio n° piste (1 = première)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map", f"0:a:{piste - 1}", "-af",
                        "aresample=48000,asetnsamples=48000,astats=metadata=1:reset=1,"
                        "ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"],
                       capture_output=True, text=True)
    vals = []
    for v in re.findall(r"RMS_level=(-?[\d.]+|-inf)", r.stdout):
        vals.append(-120.0 if v == "-inf" else max(float(v), -120.0))
    return vals


def correlation(a: list[float], b: list[float]) -> float:
    n = min(len(a), len(b))
    a, b = a[:n], b[:n]
    ma, mb = sum(a) / n, sum(b) / n
    sa = math.sqrt(sum((x - ma) ** 2 for x in a)); sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb) if sa and sb else 1.0


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("fichier", type=Path)
    ap.add_argument("--deroule", type=Path, help=T["aide_deroule"])
    ap.add_argument("--scenes", nargs="*", help=T["aide_scenes"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    if not shutil.which("ffprobe") or not shutil.which("ffmpeg"):
        print(T["ffmpeg"]); return 1
    s = sonder(a.fichier)
    if not s.get("streams"):
        print(T["illisible"].format(a.fichier)); return 1
    v = [x for x in s["streams"] if x["codec_type"] == "video"]
    au = [x for x in s["streams"] if x["codec_type"] == "audio"]
    duree = float(s["format"]["duration"])
    num, _, den = (v[0]["avg_frame_rate"] if v else "0/1").partition("/")
    ips = float(num) / float(den or 1) if v else 0
    lignes = []          # (contrôle, valeur, conforme, points)
    lignes.append((T["A1"], f"{v[0]['codec_name']} {v[0]['width']}x{v[0]['height']}" if v else T["aucune"], bool(v), 1))
    lignes.append((T["A2"], f"{v[0]['width']}x{v[0]['height']}" if v else "—",
                   bool(v) and (v[0]["width"], v[0]["height"]) == (1920, 1080), 1))
    lignes.append((T["A3"], f"{ips:.2f}", abs(ips - 30) < 0.5, 0))
    lignes.append((T["A4"], f"{duree / 60:.2f} min", 480 <= duree <= 600, 1))
    lignes.append((T["B1"], T["pistes"].format(len(au)), len(au) >= 4, 1))
    env = {}
    if len(au) >= 4:
        for p in (1, 2, 3, 4):
            env[p] = enveloppe(a.fichier, p)
        audibles = {p: max(e) if e else -120 for p, e in env.items()}
        ok = all(x > -40 for x in audibles.values())
        lignes.append((T["B2"], T["sep"].join(f"{p}: {x:.0f} dB" for p, x in audibles.items()), ok, 1))
        corr = {f"{i}-{j}": correlation(env[i], env[j]) for i, j in ((2, 3), (2, 4), (3, 4))}
        lignes.append((T["B3"], T["sep"].join(f"{k}: {c:.2f}" for k, c in corr.items()),
                       all(c < 0.8 for c in corr.values()), 1))
    if a.deroule:
        r = json.loads(a.deroule.read_text(encoding="utf-8"))
        vues = [e["scene"] for e in r.get("deroule", [])]
        attendu = a.scenes or vues
        lignes.append((T["C1"], " → ".join(vues), vues == attendu and len(vues) == 6, 1))
        im = r.get("images", {})
        perdu = max(im.get("renderSkippedFrames", 0) / max(im.get("renderTotalFrames", 1), 1),
                    im.get("outputSkippedFrames", 0) / max(im.get("outputTotalFrames", 1), 1))
        lignes.append((T["C2"], f"{100 * perdu:.2f} %", perdu < 0.005, 1))
    larg = max(len(l[0]) for l in lignes)
    for c, val, ok, pts in lignes:
        print(f"{T['oui'] if ok else T['non']}  {c:<{larg}}  {val}" + (T["pt"].format(pts) if ok and pts else ""))
    points = sum(p for _, _, ok, p in lignes if ok)
    print(T["points"].format(points, sum(p for *_, p in lignes)))
    reussi = all(ok for _, _, ok, _ in lignes)
    print(T["ok"] if reussi else T["ko"])
    return 0 if reussi else 1


if __name__ == "__main__":
    sys.exit(main())
