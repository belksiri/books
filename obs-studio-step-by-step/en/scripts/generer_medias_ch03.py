#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Médias du chapitre 3 (projet 1), générés localement et à l'identique avec FFmpeg.

- RES-CH03-001 voix-commentaire-60s.wav : signal au rythme d'une voix (bruit rose filtré 300–3 000 Hz,
  modulé en syllabes et en phrases), sans aucune voix réelle, 60 s, mono 48 kHz. Il remplace le micro
  pour le lecteur qui n'en a pas (variante sans micro du projet 1).
Sortie : medias/CH03/ et manifeste-medias-CH03.json (empreintes SHA-256). Licence proposée : CC0 1.0.
Usage : python3 generer_medias_ch03.py
"""
from __future__ import annotations

import argparse, hashlib, json, subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
FF = ["ffmpeg", "-v", "error", "-y", "-bitexact"]


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--sortie", type=Path, default=RACINE / "medias" / "CH03")
    s = ap.parse_args().sortie; s.mkdir(parents=True, exist_ok=True)
    env = "(0.5+0.5*sin(2*PI*4.3*t))*(0.6+0.4*sin(2*PI*1.1*t))*lt(mod(t,3.3),2.5)"
    f = s / "voix-commentaire-60s.wav"
    args = ["-f", "lavfi", "-i", "anoisesrc=color=pink:sample_rate=48000:duration=60:amplitude=0.6:seed=3",
            "-af", f"highpass=f=300,lowpass=f=3000,volume='{env}':eval=frame,volume=6dB", "-ac", "1", "-c:a", "pcm_s16le"]
    subprocess.run(FF + args + [str(f)], check=True)
    man = [{"id": "RES-CH03-001", "fichier": f.name, "description": "Signal au rythme d'une voix (aucune voix réelle), 60 s, mono 48 kHz",
            "octets": f.stat().st_size, "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "commande": "ffmpeg " + " ".join(args), "licence": "CC0-1.0 (proposée)", "origine": "création originale générée localement"}]
    fm = s / "manifeste-medias-CH03.json"
    autres = [x for x in json.loads(fm.read_text(encoding="utf-8")) if x["id"] != "RES-CH03-001"] if fm.exists() else []
    fm.write_text(json.dumps(man + autres, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")   # les autres ressources restent
    print(man[0]["fichier"], man[0]["octets"], man[0]["sha256"][:16])


if __name__ == "__main__":
    main()
