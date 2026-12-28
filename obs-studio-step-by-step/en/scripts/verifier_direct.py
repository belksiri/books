#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérificateur d'un direct reçu (chapitre 12, exercice 12.1 et projet 8) — OBS Studio, pas à pas.

Se branche sur le flux, comme un spectateur, l'enregistre sans le réencoder pendant la durée demandée, puis contrôle :
  - connexion : le flux existe et se lit ;
  - image : codec, définition, images par seconde ;
  - son : piste présente et non muette (niveau moyen au-dessus de −60 dB) ;
  - débit réel vidéo et audio, calculé sur les paquets reçus ;
  - intervalle entre images clés ;
  - continuité : aucun trou de plus de 0,5 s entre deux images reçues.
Il ne voit pas ce que montre l'image : regardez aussi le flux dans un lecteur (ffplay, VLC).

Prérequis : Python 3.9 ou plus récent ; FFmpeg (« ffmpeg » et « ffprobe ») dans le terminal ; OBS en train de diffuser.
Usage :
  python3 verifier_direct.py URL [--duree 60] [--definition 1920x1080] [--ips 30] [--debit 2000 6000] [--garder FICHIER.mkv]
  ex. : python3 verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60
Résultat : un tableau, puis « RÉUSSI » (code 0) ou « À REVOIR » (code 1) ; code 2 si le flux est introuvable.
Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE. La sortie --json ne change pas.
"""
from __future__ import annotations

import argparse, json, os, re, shutil, subprocess, sys, tempfile
from fractions import Fraction
from pathlib import Path

# Messages affichés, par langue. La sortie --json reste en français (format stable), quelle que soit la langue.
MESSAGES = {
    "fr": {"description": "Vérifie un direct reçu, comme un spectateur",
           "aide_duree": "secondes de réception (défaut : 60)", "aide_definition": "attendue, ex. 1920x1080",
           "aide_ips": "images par seconde attendues, ex. 30", "aide_debit": "débit vidéo attendu, kbit/s",
           "aide_cle": "intervalle maximal entre images clés, s (défaut : 4)",
           "aide_garder": "garder la copie reçue (.mkv)", "aide_json": "résultat en JSON",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg introuvable : installez-le, puis relancez.",
           "connexion": "connexion", "introuvable": "flux introuvable ou illisible :", "recues": "{:.0f} s reçues",
           "image": "image", "sans_video": "aucune piste vidéo", "ips": "images par seconde",
           "ips_val": "{:.2f} (comptées sur les images reçues)", "debit": "débit vidéo réel",
           "cles": "intervalle images clés", "cles_val": "{:.2f} s au plus ({} images clés)",
           "cles_peu": "moins de deux images clés", "continuite": "continuité",
           "trous": "{} trou(s) de plus de 0,5 s", "dp": " : ", "son": "son", "sans_audio": "aucune piste audio",
           "son_val": "{} {} Hz, {} canaux, {:.0f} kbit/s, niveau moyen {} dB",
           "oui": "OK ", "non": "NON", "ok": "RÉUSSI", "ko": "À REVOIR"},
    "en": {"description": "Checks a received live stream, as a viewer would",
           "aide_duree": "seconds of reception (default: 60)", "aide_definition": "expected, e.g. 1920x1080",
           "aide_ips": "expected frames per second, e.g. 30", "aide_debit": "expected video bitrate, kbit/s",
           "aide_cle": "maximum interval between keyframes, s (default: 4)",
           "aide_garder": "keep the received copy (.mkv)", "aide_json": "result as JSON",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "ffmpeg": "FFmpeg not found: install it, then run the script again.",
           "connexion": "connection", "introuvable": "stream not found or unreadable:", "recues": "{:.0f} s received",
           "image": "picture", "sans_video": "no video track", "ips": "frames per second",
           "ips_val": "{:.2f} (counted on the frames received)", "debit": "actual video bitrate",
           "cles": "keyframe interval", "cles_val": "{:.2f} s at most ({} keyframes)",
           "cles_peu": "fewer than two keyframes", "continuite": "continuity",
           "trous": "{} gap(s) longer than 0.5 s", "dp": ": ", "son": "sound", "sans_audio": "no audio track",
           "son_val": "{} {} Hz, {} channels, {:.0f} kbit/s, average level {} dB",
           "oui": "OK ", "non": "NO ", "ok": "PASSED", "ko": "NEEDS REVIEW"},
    "de": {"description": "Prüft einen empfangenen Livestream wie ein Zuschauer",
           "aide_duree": "Empfangsdauer in Sekunden (Standard: 60)", "aide_definition": "erwartet, z. B. 1920x1080",
           "aide_ips": "erwartete Bilder pro Sekunde, z. B. 30", "aide_debit": "erwartete Videobitrate, kbit/s",
           "aide_cle": "maximaler Abstand zwischen Keyframes, s (Standard: 4)",
           "aide_garder": "empfangene Kopie behalten (.mkv)", "aide_json": "Ergebnis als JSON",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "ffmpeg": "FFmpeg nicht gefunden: Installieren Sie es und starten Sie das Skript erneut.",
           "connexion": "Verbindung", "introuvable": "Stream nicht gefunden oder nicht lesbar:", "recues": "{:.0f} s empfangen",
           "image": "Bild", "sans_video": "keine Videospur", "ips": "Bilder pro Sekunde",
           "ips_val": "{:.2f} (gezählt an den empfangenen Bildern)", "debit": "tatsächliche Videobitrate",
           "cles": "Keyframe-Abstand", "cles_val": "höchstens {:.2f} s ({} Keyframes)",
           "cles_peu": "weniger als zwei Keyframes", "continuite": "Kontinuität",
           "trous": "{} Lücke(n) über 0,5 s", "dp": ": ", "son": "Ton", "sans_audio": "keine Audiospur",
           "son_val": "{} {} Hz, {} Kanäle, {:.0f} kbit/s, mittlerer Pegel {} dB",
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



def recevoir(url: str, duree: float, sortie: Path, attente: float = 20.0) -> tuple[bool, str]:
    """Le serveur ne connaît le flux qu'une fois la publication établie : nouvelles tentatives pendant `attente` s."""
    import time
    fin, erreur = time.monotonic() + attente, ""
    while True:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-rw_timeout", "15000000", "-i", url, "-t", str(duree),
                            "-map", "0", "-c", "copy", str(sortie)], capture_output=True, text=True, timeout=duree + 60)
        if r.returncode == 0 and sortie.exists() and sortie.stat().st_size > 0:
            return True, ""
        erreur = r.stderr[-600:]
        if time.monotonic() > fin:
            return False, erreur
        time.sleep(1.0)


def paquets(f: Path, flux: str) -> list[tuple[float, int, bool]]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", flux, "-show_entries", "packet=pts_time,size,flags",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True)
    out = []
    for l in r.stdout.splitlines():
        p = l.split(",")
        if len(p) >= 3 and p[0] not in ("", "N/A"):
            out.append((float(p[0]), int(p[1]), "K" in p[2]))
    return sorted(out)


def niveau_moyen(f: Path) -> float | None:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-map", "0:a:0", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
    return float(m.group(1)) if m else None


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("url")
    ap.add_argument("--duree", type=float, default=60.0, help=T["aide_duree"])
    ap.add_argument("--definition", default=None, help=T["aide_definition"])
    ap.add_argument("--ips", type=float, default=None, help=T["aide_ips"])
    ap.add_argument("--debit", type=float, nargs=2, default=None, metavar=("MIN", "MAX"), help=T["aide_debit"])
    ap.add_argument("--image-cle-max", type=float, default=4.0, help=T["aide_cle"])
    ap.add_argument("--garder", type=Path, default=None, help=T["aide_garder"])
    ap.add_argument("--json", action="store_true", help=T["aide_json"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print(T["ffmpeg"]); return 2
    if a.json:
        T = MESSAGES["fr"]  # le JSON garde ses valeurs françaises
    with tempfile.TemporaryDirectory() as d:
        f = a.garder or Path(d) / "direct-recu.mkv"
        ok_recu, erreur = recevoir(a.url, a.duree, f)
        if not ok_recu:
            print(f"{T['non']}  {T['connexion']:28} {T['introuvable']}", erreur.strip().splitlines()[-1:] if erreur else "")
            print(T["ko"]); return 2
        info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)],
                                         capture_output=True, text=True, check=True).stdout)
        v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
        s = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
        lignes = [(T["connexion"], T["recues"].format(a.duree), True)]
        if v is None:
            lignes.append((T["image"], T["sans_video"], False))
        else:
            pv = paquets(f, "v:0")
            dur = pv[-1][0] - pv[0][0] if len(pv) > 1 else 0
            ips = (len(pv) - 1) / dur if dur > 0 else 0
            defi = f"{v['width']}x{v['height']}"
            lignes.append((T["image"], f"{v['codec_name']} {defi}", a.definition is None or defi == a.definition))
            lignes.append((T["ips"], T["ips_val"].format(ips), a.ips is None or abs(ips - a.ips) < 0.5))
            kbps = sum(p[1] for p in pv) * 8 / 1000 / dur if dur > 0 else 0
            lignes.append((T["debit"], f"{kbps:.0f} kbit/s", a.debit is None or a.debit[0] <= kbps <= a.debit[1]))
            cles = [p[0] for p in pv if p[2]]
            ecarts = [round(b - c, 2) for c, b in zip(cles, cles[1:])]
            ic = max(ecarts) if ecarts else None
            lignes.append((T["cles"], T["cles_val"].format(ic, len(cles)) if ic else T["cles_peu"],
                           ic is not None and ic <= a.image_cle_max))
            trous = [round(b[0] - c[0], 2) for c, b in zip(pv, pv[1:]) if b[0] - c[0] > 0.5]
            lignes.append((T["continuite"], T["trous"].format(len(trous)) + (f"{T['dp']}{trous[:5]}" if trous else ""), not trous))
        if s is None:
            lignes.append((T["son"], T["sans_audio"], False))
        else:
            pa = paquets(f, "a:0")
            dura = pa[-1][0] - pa[0][0] if len(pa) > 1 else 0
            kbpa = sum(p[1] for p in pa) * 8 / 1000 / dura if dura > 0 else 0
            nv = niveau_moyen(f)
            lignes.append((T["son"], T["son_val"].format(s['codec_name'], s.get('sample_rate'), s.get('channels'), kbpa,
                                                        nv if nv is not None else '?'), nv is not None and nv > -60))
        ok = all(c for _, _, c in lignes)
        if a.json:
            print(json.dumps({"url": a.url, "lignes": [{"controle": n, "valeur": val, "conforme": c} for n, val, c in lignes],
                              "verdict": T["ok"] if ok else T["ko"]}, ensure_ascii=False))
        else:
            for n, val, c in lignes:
                print(f"{T['oui'] if c else T['non']}  {n:28} {val}")
            print(T["ko"] if not ok else T["ok"])
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
