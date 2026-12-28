#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Médias des chapitres 14 à 16, générés localement et à l'identique (FFmpeg et Pillow ; aucune donnée personnelle,
aucune voix réelle, aucune image de personne réelle, aucun accès réseau).

  CH16  RES-CH16-001 invite-60s.mp4 : « invité » simulé du projet 10. Personnage dessiné, différent de l'intervenant du
        chapitre 5 (autres couleurs, lunettes, cadrage de visioconférence) ; voix synthétique sans aucun mot, plus aiguë
        (190 Hz) que celle de Léa, qui parle quand Léa se tait (phrases décalées) ; 60 s, 1280 × 720, 30 i/s, H.264 + AAC.

La voix reprend la méthode de generer_medias_groupe_b.py (dents de scie filtrées par trois formants, découpées en
syllabes et en phrases). Sortie : compagnon/medias/CH16/ et manifeste-medias-CH16.json. Licence : CC0 1.0.
Usage : python3 generer_medias_groupe_e.py
"""
from __future__ import annotations

import math, subprocess, sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generer_medias_groupe_b import FF, RACINE, entree, manifeste  # noqa: E402

PHASE = "(190*t+(25/(2*PI*0.5))*(1-cos(2*PI*0.5*t)))"            # 190 Hz ± 25 Hz
ENV = "(0.55+0.45*sin(2*PI*4.1*t))*gte(mod(t,6.2),3.1)*lt(mod(t,6.2),5.6)"   # parle de 3,1 à 5,6 s, toutes les 6,2 s


def env_py(t: float) -> float:
    m = t % 6.2
    return (0.55 + 0.45 * math.sin(2 * math.pi * 4.1 * t)) * (1.0 if 3.1 <= m < 5.6 else 0.0)


def image_invite(t: float) -> bytes:
    l, h = 1280, 720
    im = Image.new("RGB", (l, h), (238, 228, 214)); dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, l, 70], fill=(205, 190, 172))                   # étagère du fond
    for k in range(9):
        dr.rectangle([120 + 38 * k, 18, 148 + 38 * k, 70], fill=[(27, 127, 107), (200, 100, 30), (31, 78, 140)][k % 3])
    dr.rectangle([980, 120, 1180, 360], outline=(170, 150, 130), width=8)  # cadre au mur
    ox = 640 + 5 * math.sin(2 * math.pi * 0.2 * t + 1.0)
    dr.ellipse([ox - 280, 480, ox + 280, 920], fill=(27, 127, 107))      # épaules (pull vert foncé)
    dr.rectangle([ox - 42, 410, ox + 42, 500], fill=(150, 104, 76))
    dr.ellipse([ox - 138, 132, ox + 138, 330], fill=(30, 30, 34))        # cheveux courts, derrière la tête
    dr.ellipse([ox - 125, 172, ox + 125, 455], fill=(166, 116, 86))      # tête
    cligne = (t % 3.3) < 0.12
    for dx in (-50, 50):                                                  # lunettes rondes
        dr.ellipse([ox + dx - 34, 262, ox + dx + 34, 322], outline=(30, 30, 34), width=6)
        if cligne:
            dr.line([ox + dx - 14, 292, ox + dx + 14, 292], fill=(30, 30, 34), width=5)
        else:
            dr.ellipse([ox + dx - 11, 281, ox + dx + 11, 303], fill=(30, 30, 34))
    dr.line([ox - 16, 292, ox + 16, 292], fill=(30, 30, 34), width=5)
    ouv = 4 + 32 * env_py(t) * (0.6 + 0.4 * abs(math.sin(2 * math.pi * 8.2 * t)))
    dr.rounded_rectangle([ox - 36, 380 - ouv / 2, ox + 36, 380 + ouv / 2], radius=12, fill=(110, 36, 36))
    return im.tobytes()


def ch16(d: Path) -> list[dict]:
    duree, ips = 60, 30
    src = ["-f", "lavfi", "-i", f"aevalsrc='0.6*(2*mod({PHASE},1)-1)':s=48000:d={duree}"]
    g = ("[1:a]asplit=3[fa][fb][fc];[fa]bandpass=f=820:w=140,bandpass=f=820:w=180,volume=6[f1];"
         "[fb]bandpass=f=1500:w=160,volume=3[f2];[fc]bandpass=f=2900:w=220,volume=1.5[f3];"
         f"[f1][f2][f3]amix=3:normalize=0,highpass=f=120,volume='{ENV}':eval=frame,"
         "loudnorm=I=-20:TP=-3:LRA=11,aresample=48000[a]")
    f = d / "invite-60s.mp4"
    cmd = FF + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(ips), "-i", "-"] + src + \
          ["-filter_complex", g, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-threads", "1", "-preset", "medium",
           "-crf", "20", "-pix_fmt", "yuv420p", "-g", "60", "-c:a", "aac", "-b:a", "128k", "-ac", "1",
           "-movflags", "+faststart", "-shortest", str(f)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(duree * ips):
        p.stdin.write(image_invite(i / ips))
    p.stdin.close(); p.wait()
    if p.returncode:
        raise SystemExit("ffmpeg a échoué")
    return [entree("RES-CH16-001", f, "Vidéo « invité » du projet 10 : personnage dessiné à lunettes, cadrage de visioconférence, "
                   "voix synthétique sans mot (190 Hz) qui parle de 3,1 à 5,6 s toutes les 6,2 s ; 60 s, 1280 × 720, 30 i/s, H.264 + AAC mono",
                   "Pillow (images) + ffmpeg rawvideo + aevalsrc, libx264 -crf 20, aac 128k (generer_medias_groupe_e.py, ch16)")]


def main() -> None:
    d = RACINE / "medias/CH16"; d.mkdir(parents=True, exist_ok=True)
    manifeste(d, "CH16", ch16(d))
    print("CH16 :", sorted(x.name for x in d.iterdir()))


if __name__ == "__main__":
    main()
