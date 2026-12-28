#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Médias des chapitres 9 à 11, générés localement et à l'identique (FFmpeg et Pillow ; aucune donnée personnelle,
aucune voix réelle, aucune image de personne réelle, aucun accès réseau). Même base que les chapitres 4 à 7
(generer_medias_groupe_b.py) : personnage dessiné, voix synthétique sans mots, police Aileron (domaine public).

  CH09  RES-CH09-001 fond-cours.png (diapositive de cours, sans texte) ; intervenant-terne-30s.mp4 (couleurs ternes, dominante bleue)
        RES-CH09-002 masque-rond.png, masque-coins-arrondis.png (masques 16:9), cadre-rond.png (anneau décoratif)
        RES-CH09-003 intervenant-fond-vert-30s.mp4 (personnage dessiné sur fond vert inégal, liseré vert)
        RES-CH09-004 lut-chaude.cube (LUT 3D 33³, réchauffe l'image)
        RES-CH09-005 bandeau-nom.png (fond de bandeau, le texte est une source Texte)
        RES-CH09-006 etincelles-fond-noir-10s.mp4 (points lumineux sur noir : incrustation par luminance, modes de fusion)
  CH10  RES-CH10-001 stinger-1s.webm (VP9 avec transparence, 1920 × 1080 ; image couverte de 367 à 700 ms, point de transition à 500 ms)
        RES-CH10-002 plan-1.png … plan-5.png (cinq plans de couleurs distinctes, chiffre seulement)
  CH11  RES-CH11-002 commentaire-3min.wav (voix synthétique de 3 min 10 s, sans silence de plus de 1 s)

L'application à démontrer du CH11 (RES-CH11-001 : application-demo.html et application_demonstration.py) est écrite
à la main ; elle n'est pas générée ici.

Sortie : compagnon/medias/CHnn/ et manifeste-medias-CHnn.json (empreintes SHA-256, commandes). Licence : CC0 1.0.
Usage : python3 generer_medias_groupe_c.py [--chapitres CH09 CH10 CH11]
"""
from __future__ import annotations

import argparse, math, random, subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import generer_medias_groupe_b as B
from generer_medias_groupe_b import BLEU, VERT, ORANGE, GRIS, FF, entree, manifeste, police, degrade, chaine_voix, env_py

RACINE = B.RACINE
VERT_INCRUST = (0, 177, 64)
VIOLET = (118, 72, 160)


def _video(f: Path, l: int, h: int, ips: int, images, n: int, audio: float | None = None, extra: list[str] | None = None,
           rgba: bool = False) -> list[str]:
    """Encode des images Pillow (flux brut) ; audio = durée de voix synthétique à joindre (None : sans son)."""
    pix = "rgba" if rgba else "rgb24"
    cmd = FF + ["-f", "rawvideo", "-pix_fmt", pix, "-s", f"{l}x{h}", "-r", str(ips), "-i", "-"]
    if audio:
        src, g = chaine_voix(audio, "a")
        cmd += src + ["-filter_complex", g.replace("[0]", "[1:a]"), "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "128k", "-shortest"]
    cmd += extra or ["-c:v", "libx264", "-threads", "1", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-g", "60",
                     "-movflags", "+faststart"]
    cmd += [str(f)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(images(i / ips))
    p.stdin.close()
    if p.wait():
        raise SystemExit(f"ffmpeg a échoué : {f.name}")
    return cmd


def _masque(l: int, h: int, dessin) -> Image.Image:
    s = 4
    im = Image.new("RGBA", (l * s, h * s), (0, 0, 0, 0)); dessin(ImageDraw.Draw(im), s)
    return im.resize((l, h), Image.LANCZOS)


# --- CH09 -------------------------------------------------------------------------------------------------------
def image_fond_vert(t: float, _cache: dict = {}) -> bytes:
    """Le personnage du chapitre 5 sur un fond vert d'incrustation éclairé de façon inégale, avec un liseré vert."""
    l, h = 1280, 720
    if not _cache:
        fond = Image.new("RGB", (l, h)); px = fond.load()
        for y in range(h):                               # éclairage inégal : plus clair en haut à gauche (±6 %)
            for x in range(l):
                k = 1.06 - 0.12 * (0.6 * x / l + 0.4 * y / h)
                px[x, y] = tuple(min(255, int(v * k)) for v in VERT_INCRUST)
        _cache["fond"] = fond
    fond = _cache["fond"]
    perso = Image.frombytes("RGB", (l, h), B.image_intervenant(t))
    # masque du personnage : tout ce qui diffère du fond gris clair et du sol du dessin d'origine
    gris = Image.new("RGB", (l, h), (226, 232, 240)); ImageDraw.Draw(gris).rectangle([0, 520, l, h], fill=(210, 218, 228))
    from PIL import ImageChops
    m = ImageChops.difference(perso, gris).convert("L").point(lambda v: 255 if v > 12 else 0).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.composite(perso, fond, m)
    bord = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(5)), m.filter(ImageFilter.MinFilter(5)))   # liseré : reflet du vert
    out = Image.composite(Image.blend(out, Image.new("RGB", (l, h), VERT_INCRUST), 0.35), out, bord)
    return out.tobytes()


def image_etincelles(t: float, _cache: dict = {}) -> bytes:
    l, h = 1280, 720
    if not _cache:
        r = random.Random(9)
        _cache["p"] = [(r.uniform(0, l), r.uniform(0, h), r.uniform(-30, 30), r.uniform(-60, -15), r.uniform(4, 14), r.uniform(0, 6.28),
                        r.choice([(255, 255, 255), (255, 214, 120), (255, 180, 90)])) for _ in range(90)]
    im = Image.new("RGB", (l, h), (0, 0, 0)); dr = ImageDraw.Draw(im)
    for x0, y0, vx, vy, r_, ph, c in _cache["p"]:
        x = (x0 + vx * t) % l; y = (y0 + vy * t) % h
        a = 0.55 + 0.45 * math.sin(2 * math.pi * 0.7 * t + ph)
        dr.ellipse([x - r_, y - r_, x + r_, y + r_], fill=tuple(int(v * a) for v in c))
    return im.filter(ImageFilter.GaussianBlur(3)).tobytes()


def cube_chaud(n: int = 33) -> str:
    """LUT 3D au format .cube (Adobe/Resolve) : rouges +6 %, bleus −10 %, légère courbe en S. Ordre : R varie le plus vite."""
    def s(v):  # courbe en S douce
        return v + 0.03 * math.sin(2 * math.pi * (v - 0.5))
    lignes = ["# lut-chaude.cube - original 3D LUT, companion of the book OBS Studio Pas a pas (CC0 1.0)",
              "TITLE \"Chaude\"", f"LUT_3D_SIZE {n}", "DOMAIN_MIN 0.0 0.0 0.0", "DOMAIN_MAX 1.0 1.0 1.0"]
    for b in range(n):
        for g in range(n):
            for r in range(n):
                R, G, Bv = r / (n - 1), g / (n - 1), b / (n - 1)
                R2 = min(1.0, s(R) * 1.06 + 0.015); G2 = min(1.0, s(G) * 1.01); B2 = max(0.0, s(Bv) * 0.90)
                lignes.append(f"{R2:.6f} {G2:.6f} {B2:.6f}")
    return "\n".join(lignes) + "\n"


def ch09(d: Path) -> list[dict]:
    out = []
    # RES-CH09-001 : fond de cours, sans texte (valable dans les cinq langues)
    im = degrade(1920, 1080, (246, 248, 251), (226, 232, 240)); dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, 1920, 18], fill=BLEU)
    dr.rounded_rectangle([110, 190, 1210, 860], radius=28, fill=(255, 255, 255), outline=(205, 212, 222), width=4)
    for k, (hv, c) in enumerate(((0.45, BLEU), (0.7, VERT), (0.55, ORANGE), (0.9, BLEU), (0.65, VERT))):   # histogramme
        x = 210 + 190 * k; dr.rectangle([x, 800 - int(520 * hv), x + 120, 800], fill=c)
    dr.line([180, 800, 1140, 800], fill=GRIS, width=5)
    f = d / "fond-cours.png"; im.save(f, optimize=True)
    out.append(entree("RES-CH09-001", f, "Diapositive de cours (histogramme dans un cadre, sans texte), 1920 × 1080 ; place libre à droite pour l'intervenant",
                      "Pillow : dégradé, cadre, barres (generer_medias_groupe_c.py, ch09)"))
    src = RACINE / "medias/CH05/intervenant-30s.mp4"
    f = d / "intervenant-terne-30s.mp4"
    args = ["-i", str(src), "-vf", "eq=saturation=0.55:contrast=0.80:brightness=-0.05,colorbalance=bs=0.14:bm=0.10:rs=-0.06",
            "-c:v", "libx264", "-threads", "1", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart"]
    cmd = B.ff(args, f).replace(str(RACINE) + "/", "")   # chemin relatif au dossier compagnon : aucun chemin personnel
    out.append(entree("RES-CH09-001", f, "La vidéo de l'intervenant (RES-CH05-002) aux couleurs ternes : saturation 55 %, contraste 80 %, dominante bleue ; à corriger au chapitre 9",
                      cmd + " (generer_medias_groupe_c.py, ch09)", "dérivée de RES-CH05-002 (création originale, CC0)"))
    # RES-CH09-002 : masques et cadre
    def rond(dr, s): dr.ellipse([420 * s, 0, 1500 * s, 1080 * s], fill=(255, 255, 255, 255))
    def coins(dr, s): dr.rounded_rectangle([0, 0, 1920 * s - 1, 1080 * s - 1], radius=120 * s, fill=(255, 255, 255, 255))
    for nom, fn, desc in (("masque-rond.png", rond, "Masque rond pour une source 16:9 : disque blanc opaque de la hauteur de l'image, centré ; transparent autour"),
                          ("masque-coins-arrondis.png", coins, "Masque à coins arrondis pour une source 16:9 (rayon 120 px sur 1920 × 1080)")):
        f = d / nom; _masque(1920, 1080, fn).save(f, optimize=True)
        out.append(entree("RES-CH09-002", f, desc + " ; à utiliser avec le filtre « Masque d'image/mélange »", "Pillow, suréchantillonnage ×4 (generer_medias_groupe_c.py, ch09)"))
    def anneau(dr, s):
        dr.ellipse([0, 0, 1080 * s - 1, 1080 * s - 1], fill=ORANGE + (255,))
        dr.ellipse([26 * s, 26 * s, 1054 * s, 1054 * s], fill=(255, 255, 255, 255))
        dr.ellipse([44 * s, 44 * s, 1036 * s, 1036 * s], fill=(0, 0, 0, 0))
    f = d / "cadre-rond.png"; _masque(1080, 1080, anneau).save(f, optimize=True)
    out.append(entree("RES-CH09-002", f, "Cadre rond décoratif (anneau orange et blanc, centre transparent), 1080 × 1080 : se pose sur la webcam ronde",
                      "Pillow, suréchantillonnage ×4 (generer_medias_groupe_c.py, ch09)"))
    # RES-CH09-003 : fond vert
    f = d / "intervenant-fond-vert-30s.mp4"
    cmd = _video(f, 1280, 720, 30, image_fond_vert, 30 * 30, audio=30)
    out.append(entree("RES-CH09-003", f, "Personnage dessiné (aucune personne réelle) sur fond vert d'incrustation inégalement éclairé (±6 %), liseré vert sur les bords ; 30 s, 1280 × 720, 30 i/s, H.264 + AAC",
                      "Pillow (images) + ffmpeg rawvideo … libx264 -crf 20, aac 128k (generer_medias_groupe_c.py, ch09)", "création originale générée localement (personnage de RES-CH05-002)"))
    # RES-CH09-004 : LUT
    f = d / "lut-chaude.cube"; f.write_text(cube_chaud(), encoding="ascii")
    out.append(entree("RES-CH09-004", f, "LUT 3D (33 × 33 × 33, format .cube) : réchauffe l'image (rouges +6 %, bleus −10 %, légère courbe en S)",
                      "calcul Python (generer_medias_groupe_c.py, cube_chaud)"))
    # RES-CH09-005 : fond de bandeau
    def bandeau(dr, s):
        dr.rounded_rectangle([0, 0, 1200 * s - 1, 170 * s - 1], radius=24 * s, fill=BLEU + (235,))
        dr.rounded_rectangle([0, 0, 22 * s, 170 * s - 1], radius=10 * s, fill=ORANGE + (255,))
    f = d / "bandeau-nom.png"; _masque(1200, 170, bandeau).save(f, optimize=True)
    out.append(entree("RES-CH09-005", f, "Fond de bandeau de nom (bleu translucide, liseré orange), 1200 × 170, transparent autour ; le nom et la fonction sont deux sources Texte",
                      "Pillow, suréchantillonnage ×4 (generer_medias_groupe_c.py, ch09)"))
    # RES-CH09-006 : étincelles
    f = d / "etincelles-fond-noir-10s.mp4"
    _video(f, 1280, 720, 30, image_etincelles, 300)
    out.append(entree("RES-CH09-006", f, "Points lumineux flous qui dérivent sur fond noir, 10 s, 1280 × 720, 30 i/s, H.264, sans son ; à mettre en boucle",
                      "Pillow (images, graine 9) + ffmpeg libx264 -crf 20 (generer_medias_groupe_c.py, ch09)"))
    return out


# --- CH10 -------------------------------------------------------------------------------------------------------
def image_stinger(t: float) -> bytes:
    """Un panneau bleu oblique entre par la gauche (0–400 ms), couvre toute l'image (400–600 ms), sort par la droite
    (600–1 000 ms) ; un liseré orange précède son bord avant, puis suit son bord arrière."""
    l, h, pente = 1920, 1080, 600
    im = Image.new("RGBA", (l, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    e = lambda u: 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, u)))
    course = l + 2 * pente
    avant = -pente + course * e(t / 0.4)                 # bord avant (en haut) : de −600 à l + 600
    arriere = -pente + course * e((t - 0.6) / 0.4)       # bord arrière : immobile à −600 jusqu'à 600 ms
    if avant > arriere:
        dr.polygon([(arriere, 0), (avant, 0), (avant - pente, h), (arriere - pente, h)], fill=BLEU + (255,))
    if t < 0.4:                                          # liseré devant le panneau
        dr.polygon([(avant, 0), (avant + 90, 0), (avant + 90 - pente, h), (avant - pente, h)], fill=ORANGE + (255,))
    elif t > 0.6:                                        # liseré derrière le panneau
        dr.polygon([(arriere - 90, 0), (arriere, 0), (arriere - pente, h), (arriere - 90 - pente, h)], fill=ORANGE + (255,))
    return im.tobytes()


def ch10(d: Path) -> list[dict]:
    out = []
    f = d / "stinger-1s.webm"
    _video(f, 1920, 1080, 30, image_stinger, 30, rgba=True,
           extra=["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", "-auto-alt-ref", "0", "-threads", "1"])
    out.append(entree("RES-CH10-001", f, "Transition animée (stinger) : panneau bleu oblique précédé puis suivi d'un liseré orange, sur fond transparent ; 1 s, 1920 × 1080, 30 i/s, WebM VP9 avec canal alpha ; image entièrement couverte de 367 à 700 ms (mesuré image par image sur le canal alpha décodé) : point de transition conseillé 500 ms",
                      "Pillow (images RGBA) + ffmpeg libvpx-vp9 yuva420p -crf 30 (generer_medias_groupe_c.py, ch10)"))
    coul = [BLEU, VERT, ORANGE, VIOLET, (60, 64, 72)]
    for n, c in enumerate(coul, 1):
        im = Image.new("RGB", (1920, 1080), c); dr = ImageDraw.Draw(im)
        dr.text((960, 520), str(n), font=police(560), fill=(255, 255, 255), anchor="mm")
        f = d / f"plan-{n}.png"; im.save(f, optimize=True)
        out.append(entree("RES-CH10-002", f, f"Plan n° {n} de l'exercice 10.1 : aplat de couleur et chiffre {n}, 1920 × 1080 (reconnu par verifier_sequence.py)",
                          "Pillow, police Aileron (generer_medias_groupe_c.py, ch10)"))
    return out


# --- CH11 -------------------------------------------------------------------------------------------------------
def ch11(d: Path) -> list[dict]:
    src, g = chaine_voix(190)
    f = d / "commentaire-3min.wav"
    cmd = B.ff(src + ["-filter_complex", g, "-map", "[v]", "-c:a", "pcm_s16le"], f)
    return [entree("RES-CH11-002", f, "Commentaire de démonstration : voix synthétique sans mots, 3 min 10 s, mono 48 kHz, −20 LUFS ; phrases de 2,3 s séparées de 0,8 s",
                   cmd + " (generer_medias_groupe_c.py, ch11)")]


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--chapitres", nargs="*", default=["CH09", "CH10", "CH11"])
    a = ap.parse_args()
    for ch in a.chapitres:
        d = RACINE / "medias" / ch; d.mkdir(parents=True, exist_ok=True)
        e = {"CH09": ch09, "CH10": ch10, "CH11": ch11}[ch](d)
        manifeste(d, ch, e)
        for x in e:
            print(ch, x["id"], x["fichier"], x["octets"], x["sha256"][:12])


if __name__ == "__main__":
    main()
