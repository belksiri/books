#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérificateur d'enregistrement (chapitre 8) — OBS Studio, pas à pas.

Affiche ce qu'un fichier contient réellement : conteneur, codec, résolution, images par seconde, durée,
débit moyen, taille et consommation d'espace par minute. Compare, si on les indique, aux valeurs attendues.

Prérequis : Python 3.9 ou plus récent ; FFmpeg (commande « ffprobe ») accessible dans le terminal.
Usage :
  python3 verifier_enregistrement.py FICHIER
  python3 verifier_enregistrement.py FICHIER --resolution 1920x1080 --ips 30 --codec h264 --duree-min 20
Résultat : un tableau, puis « RÉUSSI » (code 0) ou « À REVOIR » (code 1) si une valeur attendue n'est pas trouvée.
Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE.
"""
from __future__ import annotations

import argparse, json, os, shutil, subprocess, sys
from fractions import Fraction
from pathlib import Path

# Messages affichés, par langue (les noms d'options et les codes de sortie ne changent pas).
MESSAGES = {
    "fr": {"description": "Vérifie un enregistrement d'OBS Studio.",
           "aide_resolution": "ex. 1920x1080", "aide_ips": "images par seconde attendues, ex. 30 ou 60",
           "aide_codec": "h264, hevc, av1 ou prores", "aide_duree_min": "durée minimale en secondes",
           "aide_pistes": "nombre de pistes audio attendu",
           "aide_langue": "langue des messages (défaut : fr, ou la variable OBS_PAS_A_PAS_LANGUE)",
           "ffprobe": "La commande « ffprobe » est introuvable : installez FFmpeg (voir LISEZMOI du compagnon).",
           "illisible": "À REVOIR : fichier illisible (enregistrement interrompu ? essayez Fichier > Convertir des enregistrements).",
           "conteneur": "Conteneur", "codec": "Codec vidéo", "aucun": "aucun", "resolution": "Résolution",
           "ips": "Images par seconde", "pistes": "Pistes audio", "duree": "Durée", "debit": "Débit moyen",
           "sep_milliers": " ", "taille": "Taille", "mo": "Mo", "espace": "Espace par minute", "mo_min": "Mo/min",
           "e_resolution": "résolution attendue {}", "e_ips": "{:g} images par seconde attendues",
           "e_codec": "codec attendu {}", "e_duree": "durée minimale {:g} s",
           "e_pistes": "{} piste(s) audio attendue(s)", "a_revoir": "À REVOIR : ", "sep": " ; ",
           "reussi": "RÉUSSI", "conformes": " : valeurs conformes à ce qui était attendu."},
    "en": {"description": "Checks an OBS Studio recording.",
           "aide_resolution": "e.g. 1920x1080", "aide_ips": "expected frames per second, e.g. 30 or 60",
           "aide_codec": "h264, hevc, av1 or prores", "aide_duree_min": "minimum duration in seconds",
           "aide_pistes": "expected number of audio tracks",
           "aide_langue": "language of the messages (default: fr, or the OBS_PAS_A_PAS_LANGUE variable)",
           "ffprobe": "The “ffprobe” command was not found: install FFmpeg (see README.md in the companion files).",
           "illisible": "NEEDS REVIEW: unreadable file (interrupted recording? try File > Remux Recordings).",
           "conteneur": "Container", "codec": "Video codec", "aucun": "none", "resolution": "Resolution",
           "ips": "Frames per second", "pistes": "Audio tracks", "duree": "Duration", "debit": "Average bitrate",
           "sep_milliers": ",", "taille": "Size", "mo": "MB", "espace": "Space per minute", "mo_min": "MB/min",
           "e_resolution": "expected resolution {}", "e_ips": "{:g} frames per second expected",
           "e_codec": "expected codec {}", "e_duree": "minimum duration {:g} s",
           "e_pistes": "{} audio track(s) expected", "a_revoir": "NEEDS REVIEW: ", "sep": "; ",
           "reussi": "PASSED", "conformes": ": the values match what was expected."},
    "de": {"description": "Prüft eine Aufnahme von OBS Studio.",
           "aide_resolution": "z. B. 1920x1080", "aide_ips": "erwartete Bilder pro Sekunde, z. B. 30 oder 60",
           "aide_codec": "h264, hevc, av1 oder prores", "aide_duree_min": "Mindestdauer in Sekunden",
           "aide_pistes": "erwartete Anzahl der Audiospuren",
           "aide_langue": "Sprache der Meldungen (Standard: fr oder die Variable OBS_PAS_A_PAS_LANGUE)",
           "ffprobe": "Der Befehl „ffprobe“ wurde nicht gefunden: Installieren Sie FFmpeg (siehe LISEZMOI.md im Begleitmaterial).",
           "illisible": "PRÜFEN: Datei nicht lesbar (Aufnahme unterbrochen? Versuchen Sie Datei > Aufnahmen remuxen).",
           "conteneur": "Container", "codec": "Videocodec", "aucun": "keiner", "resolution": "Auflösung",
           "ips": "Bilder pro Sekunde", "pistes": "Audiospuren", "duree": "Dauer", "debit": "Mittlere Bitrate",
           "sep_milliers": ".", "taille": "Größe", "mo": "MB", "espace": "Speicher pro Minute", "mo_min": "MB/min",
           "e_resolution": "erwartete Auflösung {}", "e_ips": "{:g} Bilder pro Sekunde erwartet",
           "e_codec": "erwarteter Codec {}", "e_duree": "Mindestdauer {:g} s",
           "e_pistes": "{} Audiospur(en) erwartet", "a_revoir": "PRÜFEN: ", "sep": "; ",
           "reussi": "BESTANDEN", "conformes": ": Die Werte entsprechen den Erwartungen."},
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


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    ap = argparse.ArgumentParser(description=T["description"])
    ap.add_argument("fichier", type=Path)
    ap.add_argument("--resolution", help=T["aide_resolution"])
    ap.add_argument("--ips", type=float, help=T["aide_ips"])
    ap.add_argument("--codec", help=T["aide_codec"])
    ap.add_argument("--duree-min", type=float, help=T["aide_duree_min"])
    ap.add_argument("--pistes-audio", type=int, help=T["aide_pistes"])
    ap.add_argument("--langue", choices=LANGUES, default=lg, help=T["aide_langue"])
    a = ap.parse_args()
    if not shutil.which("ffprobe"):
        print(T["ffprobe"]); return 2
    r = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(a.fichier)],
                       capture_output=True, text=True)
    try:
        info = json.loads(r.stdout); fmt = info["format"]
    except (json.JSONDecodeError, KeyError):
        print(T["illisible"]); return 1
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    audio = [s for s in info["streams"] if s["codec_type"] == "audio"]
    duree = float(fmt.get("duration", 0)); octets = int(fmt.get("size", a.fichier.stat().st_size))
    ips = float(Fraction(v["avg_frame_rate"])) if v and v.get("avg_frame_rate", "0/0") != "0/0" else None
    lignes = [(T["conteneur"], fmt["format_name"]),
              (T["codec"], f"{v['codec_name']} ({v.get('profile', '?')})" if v else T["aucun"]),
              (T["resolution"], f"{v['width']}x{v['height']}" if v else "—"),
              (T["ips"], f"{ips:.2f}" if ips else "—"),
              (T["pistes"], str(len(audio))),
              (T["duree"], f"{duree:.1f} s"),
              (T["debit"], f"{octets * 8 / duree / 1000:,.0f} kbit/s".replace(",", T["sep_milliers"]) if duree else "—"),
              (T["taille"], f"{octets / 1e6:.1f} {T['mo']}"),
              (T["espace"], f"{octets / 1e6 / duree * 60:.1f} {T['mo_min']}" if duree else "—")]
    for k, val in lignes:
        print(f"  {k:20} {val}")
    ecarts = []
    if a.resolution and (not v or f"{v['width']}x{v['height']}" != a.resolution.lower()):
        ecarts.append(T["e_resolution"].format(a.resolution))
    if a.ips and (not ips or abs(ips - a.ips) > 0.5):
        ecarts.append(T["e_ips"].format(a.ips))
    if a.codec and (not v or v["codec_name"] != a.codec.lower()):
        ecarts.append(T["e_codec"].format(a.codec))
    if a.duree_min and duree < a.duree_min:
        ecarts.append(T["e_duree"].format(a.duree_min))
    if a.pistes_audio is not None and len(audio) != a.pistes_audio:
        ecarts.append(T["e_pistes"].format(a.pistes_audio))
    if ecarts:
        print(T["a_revoir"] + T["sep"].join(ecarts)); return 1
    print(T["reussi"] + (T["conformes"] if any(vars(a)[k] for k in ("resolution", "ips", "codec", "duree_min")) else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
