#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Médias des chapitres 4 à 7, générés localement et à l'identique (FFmpeg et Pillow ; aucune donnée personnelle,
aucune voix réelle, aucune image de personne réelle, aucun accès réseau).

Base sonore commune : une « voix » synthétique voisée, sans aucun mot (onde en dents de scie à 115 Hz, hauteur
variable, filtrée par trois formants de voyelle, découpée en syllabes et en phrases). Contrairement au signal du
chapitre 3 (bruit filtré), elle a une hauteur, comme une voix : les filtres de voix (suppression du bruit, porte,
compresseur) la traitent donc comme une voix.

  CH04  RES-CH04-001 fond-accueil.png, fond-fin.png (1920 × 1080, sans texte)
        RES-CH04-002 logo-fictif.png (512 × 512, transparent ; marque abstraite, sans mot : aucune marque existante)
  CH05  RES-CH05-002 intervenant-30s.mp4 (personnage dessiné, plan de buste, bouche animée par la voix ; 1280 × 720, 30 i/s)
        RES-CH05-003 diapo-1.png … diapo-3.png (1920 × 1080, chiffres seulement : valables dans toutes les langues)
        RES-CH05-004 titre.<lg>.txt (titre lu par une source Texte)
        RES-CH05-005 bandeau-horloge.html (bandeau et horloge sur fond transparent, ?lg=)
  CH06  RES-CH06-001 voix-trop-forte-30s.wav (crêtes à −0,1 dBFS, écrêtée)
        RES-CH06-002 clap-image.mp4 + clap-son-200ms.wav (éclair blanc toutes les 2 s ; le son arrive 200 ms après l'image)
        RES-CH06-003 voix-demo-30s.wav (niveau correct : crêtes vers −6 dBFS)
        RES-CH06-004 voix-gauche-seule-30s.wav (stéréo, voix dans le seul canal gauche)
  CH07  RES-CH07-001 voix-bruitee-30s.wav (voix + souffle + ventilateur + clics de clavier)
        RES-CH07-002 musique-fond-30s.wav (accords tenus, stéréo)

Sortie : compagnon/medias/CHnn/ et manifeste-medias-CHnn.json (empreintes SHA-256, commandes). Licence : CC0 1.0.
Usage : python3 generer_medias_groupe_b.py [--chapitres CH04 CH05 CH06 CH07]
"""
from __future__ import annotations

import argparse, hashlib, json, math, subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RACINE = Path(__file__).resolve().parents[1]
FF = ["ffmpeg", "-v", "error", "-y", "-bitexact"]
LANGUES = ("fr", "en", "de", "es", "nl")
BLEU, VERT, ORANGE, GRIS = (31, 78, 140), (27, 127, 107), (200, 100, 30), (95, 107, 122)

# --- voix synthétique voisée (expression FFmpeg) -------------------------------------------------------------
PHASE = "(115*t+(18/(2*PI*0.6))*(1-cos(2*PI*0.6*t)))"           # 115 Hz ± 18 Hz : intonation lente
ENV = "(0.55+0.45*sin(2*PI*3.7*t))*lt(mod(t,3.1),2.3)"          # syllabes (3,7 par seconde), phrases de 2,3 s


def env_py(t: float) -> float:
    return (0.55 + 0.45 * math.sin(2 * math.pi * 3.7 * t)) * (1.0 if (t % 3.1) < 2.3 else 0.0)


def chaine_voix(duree: float, sortie: str = "v") -> tuple[list[str], str]:
    """Entrée lavfi et graphe : produit le flux [sortie] (mono 48 kHz, intensité −20 LUFS environ)."""
    src = ["-f", "lavfi", "-i", f"aevalsrc='0.6*(2*mod({PHASE},1)-1)':s=48000:d={duree}"]
    g = ("[0]asplit=3[fa][fb][fc];[fa]bandpass=f=730:w=120,bandpass=f=730:w=160,volume=6[f1];"
         "[fb]bandpass=f=1100:w=140,volume=3[f2];[fc]bandpass=f=2450:w=200,volume=1.5[f3];"
         f"[f1][f2][f3]amix=3:normalize=0,highpass=f=90,volume='{ENV}':eval=frame,"
         f"loudnorm=I=-20:TP=-3:LRA=11,aresample=48000[{sortie}]")
    return src, g


def sha(f: Path) -> str:
    return hashlib.sha256(f.read_bytes()).hexdigest()


def entree(ident: str, f: Path, description: str, commande: str, origine: str = "création originale générée localement") -> dict:
    return {"id": ident, "fichier": f.name, "description": description, "octets": f.stat().st_size, "sha256": sha(f),
            "commande": commande, "licence": "CC0-1.0", "origine": origine}


def ff(args: list[str], f: Path) -> str:
    subprocess.run(FF + args + [str(f)], check=True)
    return "ffmpeg " + " ".join(args)


def manifeste(dossier: Path, chapitre: str, entrees: list[dict]) -> None:
    fm = dossier / f"manifeste-medias-{chapitre}.json"
    ids = {e["id"] + e["fichier"] for e in entrees}
    autres = [x for x in json.loads(fm.read_text(encoding="utf-8")) if x["id"] + x["fichier"] not in ids] if fm.exists() else []
    fm.write_text(json.dumps(entrees + autres, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def police(taille: int) -> ImageFont.FreeTypeFont:
    return ImageFont.load_default(size=taille)          # Aileron, police du domaine public livrée avec Pillow


# --- CH04 -------------------------------------------------------------------------------------------------------
def degrade(l: int, h: int, c1, c2) -> Image.Image:
    im = Image.new("RGB", (l, h)); px = im.load()
    for y in range(h):
        for x in range(0, l):
            k = (x / l * 0.6 + y / h * 0.4)
            px[x, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))
    return im


def ch04(d: Path) -> list[dict]:
    out = []
    for nom, c1, c2 in (("fond-accueil.png", (24, 52, 96), (31, 110, 140)), ("fond-fin.png", (40, 40, 52), (31, 78, 140))):
        im = degrade(1920, 1080, c1, c2); dr = ImageDraw.Draw(im, "RGBA")
        for i in range(7):                                   # cercles décoratifs, translucides
            r = 120 + 70 * i
            dr.ellipse([1500 - r, 900 - r, 1500 + r, 900 + r], outline=(255, 255, 255, 26), width=6)
        dr.rectangle([0, 1040, 1920, 1080], fill=ORANGE + (255,))
        f = d / nom; im.save(f, optimize=True)
        out.append(entree("RES-CH04-001", f, f"Image de fond du projet 2 ({'scène Accueil' if 'accueil' in nom else 'scène Fin'}), 1920 × 1080, sans texte",
                          "Pillow : dégradé, cercles, bande orange (generer_medias_groupe_b.py, ch04)"))
    s = 4; L = 512 * s
    im = Image.new("RGBA", (L, L), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([40 * s, 40 * s, 472 * s, 472 * s], radius=96 * s, fill=(255, 255, 255, 235))
    dr.polygon([(150 * s, 360 * s), (256 * s, 140 * s), (362 * s, 360 * s)], fill=BLEU + (255,))
    dr.ellipse([300 * s, 120 * s, 400 * s, 220 * s], fill=ORANGE + (255,))
    dr.rectangle([130 * s, 370 * s, 382 * s, 398 * s], fill=VERT + (255,))
    im = im.resize((512, 512), Image.LANCZOS)
    f = d / "logo-fictif.png"; im.save(f, optimize=True)
    out.append(entree("RES-CH04-002", f, "Logo fictif (marque abstraite sans mot), 512 × 512, fond transparent",
                      "Pillow : carré arrondi, triangle, disque, barre (generer_medias_groupe_b.py, ch04)"))
    return out


# --- CH05 -------------------------------------------------------------------------------------------------------
def image_intervenant(t: float) -> bytes:
    """Personnage dessiné (aucune personne réelle) : plan de buste, clignement des yeux, bouche ouverte selon la voix."""
    l, h = 1280, 720
    im = Image.new("RGB", (l, h), (226, 232, 240)); dr = ImageDraw.Draw(im)
    dr.rectangle([0, 520, l, h], fill=(210, 218, 228))
    ox = 640 + 6 * math.sin(2 * math.pi * 0.25 * t)                   # léger balancement
    dr.ellipse([ox - 260, 470, ox + 260, 900], fill=BLEU)                # épaules
    dr.rectangle([ox - 45, 400, ox + 45, 500], fill=(222, 178, 140))     # cou
    dr.ellipse([ox - 130, 150, ox + 130, 450], fill=(232, 190, 152))     # tête
    dr.chord([ox - 140, 120, ox + 140, 330], 180, 360, fill=(70, 50, 40))  # cheveux
    cligne = (t % 4.0) < 0.12
    for dx in (-50, 50):
        if cligne:
            dr.line([ox + dx - 16, 290, ox + dx + 16, 290], fill=(40, 40, 40), width=5)
        else:
            dr.ellipse([ox + dx - 14, 276, ox + dx + 14, 304], fill=(40, 40, 40))
    ouv = 4 + 36 * env_py(t) * (0.6 + 0.4 * abs(math.sin(2 * math.pi * 7.4 * t)))
    dr.rounded_rectangle([ox - 40, 370 - ouv / 2, ox + 40, 370 + ouv / 2], radius=12, fill=(120, 40, 40))
    return im.tobytes()


def ch05(d: Path) -> list[dict]:
    out = []
    duree, ips = 30, 30
    src, g = chaine_voix(duree, "a")
    f = d / "intervenant-30s.mp4"
    cmd = FF + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(ips), "-i", "-"] + \
          [x if x != "[0]" else x for x in src] + \
          ["-filter_complex", g.replace("[0]", "[1:a]"), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-threads", "1",
           "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-g", "60", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", "-shortest", str(f)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(duree * ips):
        p.stdin.write(image_intervenant(i / ips))
    p.stdin.close(); p.wait()
    out.append(entree("RES-CH05-002", f, "Vidéo « intervenant » : personnage dessiné en plan de buste, bouche animée par la voix synthétique ; 30 s, 1280 × 720, 30 i/s, H.264 + AAC ; à mettre en boucle",
                      "Pillow (images) + " + " ".join(cmd[:4]) + " … libx264 -crf 20, aac 128k (generer_medias_groupe_b.py, ch05)"))
    for n, coul in ((1, BLEU), (2, VERT), (3, ORANGE)):
        im = degrade(1920, 1080, (244, 246, 249), (221, 227, 234)); dr = ImageDraw.Draw(im)
        dr.rectangle([0, 0, 40, 1080], fill=coul)
        dr.text((960, 520), str(n), font=police(420), fill=coul, anchor="mm")
        for k in range(3):
            dr.rounded_rectangle([660 + 220 * k, 820, 840 + 220 * k, 850], radius=15, fill=coul if k < n else (200, 206, 214))
        f = d / f"diapo-{n}.png"; im.save(f, optimize=True)
        out.append(entree("RES-CH05-003", f, f"Diapositive {n} sur 3 (chiffre et repères de progression, sans texte), 1920 × 1080",
                          "Pillow, police Aileron (domaine public, livrée avec Pillow)"))
    titres = {"fr": "Atelier du jeudi : réglages de base", "en": "Thursday workshop: basic settings",
              "de": "Donnerstags-Workshop: Grundeinstellungen", "es": "Taller del jueves: ajustes básicos",
              "nl": "Donderdagworkshop: basisinstellingen"}
    for lg in LANGUES:
        f = d / f"titre.{lg}.txt"; f.write_text(titres[lg] + "\n", encoding="utf-8")
        out.append(entree("RES-CH05-004", f, f"Titre lu par une source Texte (« lire depuis un fichier »), langue {lg}", "écrit à la main", "création originale"))
    f = d / "bandeau-horloge.html"
    out.append(entree("RES-CH05-005", f, "Bandeau de titre et horloge, fond transparent, pour une source Navigateur ; fr, en, de, es, nl (?lg=)",
                      "écrit à la main (HTML, CSS, JavaScript ; aucune ressource externe, aucun accès réseau)", "création originale")
               if f.exists() else {})
    return [e for e in out if e]


# --- CH06 -------------------------------------------------------------------------------------------------------
def ch06(d: Path) -> list[dict]:
    out = []
    src, g = chaine_voix(30)
    f = d / "voix-demo-30s.wav"
    c = ff(src + ["-filter_complex", g + ";[v]volume=4dB,alimiter=limit=0.5:level=0[o]", "-map", "[o]", "-ac", "1", "-c:a", "pcm_s16le"], f)
    out.append(entree("RES-CH06-003", f, "Voix synthétique (aucun mot), niveau correct : crêtes vers −6 dBFS ; 30 s, mono 48 kHz", c))
    f = d / "voix-trop-forte-30s.wav"
    c = ff(src + ["-filter_complex", g + ";[v]volume=22dB,alimiter=limit=0.99:level=0:attack=0.1:release=1[o]", "-map", "[o]", "-ac", "1", "-c:a", "pcm_s16le"], f)
    out.append(entree("RES-CH06-001", f, "Voix trop forte : crêtes à 0 dBFS, son écrêté ; à régler avec le curseur du mélangeur (exercice 6.1) ; 30 s, mono 48 kHz", c))
    f = d / "voix-gauche-seule-30s.wav"
    c = ff(src + ["-filter_complex", g + ";[v]volume=4dB,alimiter=limit=0.5:level=0,pan=stereo|c0=c0|c1=0*c0[o]", "-map", "[o]", "-c:a", "pcm_s16le"], f)
    out.append(entree("RES-CH06-004", f, "Voix dans le seul canal gauche (stéréo) : le défaut « son dans une seule oreille », corrigé par l'option Mono", c))
    # clap en deux sources (comme une webcam et un micro) : l'image seule, avec un éclair blanc d'une image toutes les
    # 2 s (à 1 s, 3 s, …), et le son seul, dont le « tic » arrive 200 ms après chaque éclair. Dans un seul fichier, OBS
    # garde l'image et le son ensemble : le décalage de synchronisation n'y change rien (essais T06-S01, T06-S02).
    f = d / "clap-image.mp4"
    c = ff(["-f", "lavfi", "-i", "color=c=0x1F4E8C:s=1280x720:r=30:d=20",
            "-vf", "drawbox=x=0:y=0:w=iw:h=ih:color=white:t=fill:enable='lt(mod(t-1,2),1/30)*gte(t,1)'",
            "-c:v", "libx264", "-threads", "1", "-crf", "20", "-pix_fmt", "yuv420p", "-g", "30", "-an"], f)
    out.append(entree("RES-CH06-002", f, "Clap, image seule : un éclair blanc toutes les 2 s (à partir de 1 s) ; 20 s, 1280 × 720, 30 i/s, sans son", c))
    f = d / "clap-son-200ms.wav"
    c = ff(["-f", "lavfi", "-i", "aevalsrc='0.9*sin(2*PI*1800*t)*exp(-60*mod(t-1.2,2))*gte(t,1.2)':s=48000:d=20", "-c:a", "pcm_s16le"], f)
    out.append(entree("RES-CH06-002", f, "Clap, son seul : un « tic » toutes les 2 s, 200 ms après chaque éclair de clap-image.mp4 ; 20 s, mono 48 kHz", c))
    return out


# --- CH07 -------------------------------------------------------------------------------------------------------
def ch07(d: Path) -> list[dict]:
    out = []
    src, g = chaine_voix(30)
    bruit = ["-f", "lavfi", "-i", "anoisesrc=color=white:sample_rate=48000:duration=30:amplitude=0.012:seed=11",
             "-f", "lavfi", "-i", "anoisesrc=color=brown:sample_rate=48000:duration=30:amplitude=0.05:seed=12",
             "-f", "lavfi", "-i", "aevalsrc='0.006*sin(2*PI*120*t)+0.003*sin(2*PI*240*t)':s=48000:d=30",
             "-f", "lavfi", "-i", "anoisesrc=color=white:sample_rate=48000:duration=30:amplitude=0.15:seed=13"]
    clics = "lt(mod(t*5.3+0.4*sin(t*2.1),1),0.012)*between(mod(t,3.1),2.35,3.05)"     # clavier : dans les silences
    graphe = (g + ";[v]volume=4dB[voix];[1]highpass=f=3000[souffle];[2]lowpass=f=400[vent];"
              f"[4]highpass=f=1500,volume='{clics}':eval=frame[clav];"
              "[voix][souffle][vent][3][clav]amix=5:normalize=0,alimiter=limit=0.9:level=0[o]")
    f = d / "voix-bruitee-30s.wav"
    c = ff(src + bruit + ["-filter_complex", graphe, "-map", "[o]", "-ac", "1", "-c:a", "pcm_s16le"], f)
    out.append(entree("RES-CH07-001", f, "Voix bruitée : voix synthétique + souffle aigu + ventilateur (bruit grave et ronflement à 120 Hz) + clics de clavier dans les silences ; 30 s, mono 48 kHz", c))
    f = d / "musique-fond-30s.wav"
    acc = "+".join(f"0.06*sin(2*PI*{fq}*t)" for fq in (220, 277.18, 329.63, 440))
    acc2 = "+".join(f"0.06*sin(2*PI*{fq}*t)" for fq in (196, 246.94, 293.66, 392))
    expr = f"if(lt(mod(t,4),2),{acc},{acc2})*(0.8+0.2*sin(2*PI*0.5*t))"
    c = ff(["-f", "lavfi", "-i", f"aevalsrc='{expr}|{expr}':s=48000:d=30", "-af", "lowpass=f=2500,volume=3dB", "-c:a", "pcm_s16le"], f)
    out.append(entree("RES-CH07-002", f, "Musique de fond : deux accords tenus en alternance, stéréo, 30 s ; pour la compression par sidechain", c))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--chapitres", nargs="*", default=["CH04", "CH05", "CH06", "CH07"])
    a = ap.parse_args()
    for ch in a.chapitres:
        d = RACINE / "medias" / ch; d.mkdir(parents=True, exist_ok=True)
        e = {"CH04": ch04, "CH05": ch05, "CH06": ch06, "CH07": ch07}[ch](d)
        manifeste(d, ch, e)
        for x in e:
            print(ch, x["id"], x["fichier"], x["octets"], x["sha256"][:12])


if __name__ == "__main__":
    main()
