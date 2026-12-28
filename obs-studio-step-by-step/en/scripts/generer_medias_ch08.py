#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Génère les médias de démonstration du chapitre 8 (RES-CH08-*), originaux et déterministes.

- RES-CH08-001 musique-demo-30s.wav : « musique » de synthèse (accords en sinusoïdes), 48 kHz stéréo.
- RES-CH08-002 voix-demo-30s.wav : signal imitant le rythme d'une voix (bruit filtré 300–3 000 Hz,
  modulé en syllabes et en phrases), sans aucune voix réelle. 48 kHz mono.
- RES-CH08-003 demo-ch08-1080p60-20s.mp4 : vidéo 1920 × 1080, 60 i/s, 20 s, au contenu mixte proche d'un
  tutoriel (diapositive fixe, fond animé, fenêtre mobile, encart détaillé).
- RES-CH08-005 demo-ch08-diapo.png : diapositive de démonstration (texte).
- RES-CH08-004 demo-ch08-titre.png : panneau de titre (texte de démonstration).

Outils : FFmpeg (sources lavfi) et Pillow. Licence proposée des médias : CC0-1.0.
Police DejaVu Sans : dossier de la variable DEJAVU_DIR (défaut : celui de TinyTeX sous macOS).
Usage : python3 compagnon/scripts/generer_medias_ch08.py [--sortie compagnon/medias/CH08] [--langue fr|en|de]
  --langue en|de : seuls les médias à texte (diapositive, vidéo, titre) sont produits, sous le nom
  <nom>.<lg>.<ext>, à côté des fichiers français ; leurs entrées sont ajoutées au manifeste existant (« langue »).
  Sans l'option (fr) : sortie inchangée.
"""
from __future__ import annotations

import argparse, hashlib, json, os, subprocess
from pathlib import Path

FF = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
RACINE = Path(__file__).resolve().parents[1]
# Textes des médias (en et de traduits d'après le chapitre 8 de chaque langue et les libellés d'OBS 33.0.3)
TEXTES = {
    "fr": {"titre_diapo": "Réglages d'enregistrement",
           "lignes": ["• Résolution de base : 1920 × 1080", "• Résolution de sortie : 1920 × 1080", "• Images par seconde : 30 ou 60",
                      "• Encodeur : matériel ou logiciel", "• Format : MKV, MOV ou MP4 hybride", "• Pistes audio : 1 à 6"],
           "formule": ["débit (Mbit/s) × durée (s) ÷ 8 = taille (Mo)", "8 × 600 ÷ 8 = 600 Mo pour 10 min"],
           "titre": "OBS Studio — Pas à pas · Démonstration du chapitre 8"},
    "en": {"titre_diapo": "Recording settings",
           "lignes": ["• Base resolution: 1920 × 1080", "• Output resolution: 1920 × 1080", "• Frames per second: 30 or 60",
                      "• Encoder: hardware or software", "• Format: MKV, MOV or Hybrid MP4", "• Audio tracks: 1 to 6"],
           "formule": ["bitrate (Mb/s) × duration (s) ÷ 8 = size (MB)", "8 × 600 ÷ 8 = 600 MB for 10 min"],
           "titre": "OBS Studio — Step by Step · Chapter 8 demo"},
    "de": {"titre_diapo": "Aufnahmeeinstellungen",
           "lignes": ["• Basisauflösung: 1920 × 1080", "• Ausgabeauflösung: 1920 × 1080", "• Bilder pro Sekunde: 30 oder 60",
                      "• Encoder: Hardware oder Software", "• Format: MKV, MOV oder hybrides MP4", "• Audiospuren: 1 bis 6"],
           "formule": ["Bitrate (Mbit/s) × Dauer (s) ÷ 8 = Größe (MB)", "8 × 600 ÷ 8 = 600 MB für 10 min"],
           "titre": "OBS Studio — Schritt für Schritt · Demo zu Kapitel 8"},
}


def sha(f: Path) -> str:
    return hashlib.sha256(f.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", type=Path, default=RACINE / "medias" / "CH08")
    ap.add_argument("--langue", default="fr", choices=sorted(TEXTES))
    a = ap.parse_args()
    s = a.sortie; s.mkdir(parents=True, exist_ok=True)
    medias = []
    lg = a.langue; TX = TEXTES[lg]
    nom_lg = lambda n: n if lg == "fr" else n.replace(".", f".{lg}.", 1)     # demo-ch08-diapo.png → demo-ch08-diapo.en.png

    def ff(id_, nom, desc, args):
        f = s / nom
        subprocess.run(FF + args + [str(f)], check=True)
        medias.append({"id": id_, "fichier": nom, "description": desc, "octets": f.stat().st_size,
                       "sha256": sha(f), "commande": "ffmpeg " + " ".join(a.replace(str(s) + "/", "") for a in args),   # chemins relatifs : aucun chemin personnel "licence": "CC0-1.0 (proposée)",
                       "origine": "création originale générée localement"})

    if lg == "fr":
        audio(ff)
    _images_video(s, TX, nom_lg, ff, medias, lg)
    if lg != "fr":
        for m in medias:
            m["langue"] = lg
            m.setdefault("licence", "CC0-1.0 (proposée)")   # l'entrée vidéo de ff() n'a pas de licence ; sortie fr inchangée
    man = s / "manifeste-medias-CH08.json"
    if lg == "fr":
        man.write_text(json.dumps({"generateur": "compagnon/scripts/generer_medias_ch08.py", "medias": medias}, ensure_ascii=False, indent=2))
    else:                                     # entrées de la langue ajoutées ou remplacées ; entrées françaises intactes
        d = json.loads(man.read_text(encoding="utf-8"))
        noms = {m["fichier"] for m in medias}
        d["medias"] = [m for m in d["medias"] if m["fichier"] not in noms] + medias
        man.write_text(json.dumps(d, ensure_ascii=False, indent=2))
    print(json.dumps([(m["id"], m["fichier"], m["octets"]) for m in medias], ensure_ascii=False))


def audio(ff) -> None:
    # Musique : suite d'accords (do, la mineur, fa, sol), 2 s chacun, enveloppe douce.
    notes = [(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    terme = []
    for i, acc in enumerate(notes):
        cond = f"between(mod(t,8),{2*i},{2*i+2})"
        somme = "+".join(f"sin(2*PI*{f}*t)+0.3*sin(4*PI*{f}*t)" for f in acc)
        terme.append(f"{cond}*({somme})")
    expr = f"0.09*({'+'.join(terme)})*(0.6+0.4*sin(2*PI*0.5*t))"
    ff("RES-CH08-001", "musique-demo-30s.wav", "Musique de synthèse, accords, 30 s, stéréo 48 kHz",
       ["-f", "lavfi", "-i", f"aevalsrc=exprs='{expr}|{expr}':s=48000:d=30", "-c:a", "pcm_s16le"])
    # Voix : bruit rose filtré, modulé à ~4 syllabes/s, phrases de 2,5 s séparées de 0,8 s de silence.
    env = "(0.5+0.5*sin(2*PI*4.3*t))*(0.6+0.4*sin(2*PI*1.1*t))*lt(mod(t,3.3),2.5)"
    ff("RES-CH08-002", "voix-demo-30s.wav", "Signal au rythme d'une voix (aucune voix réelle), 30 s, mono 48 kHz",
       ["-f", "lavfi", "-i", "anoisesrc=color=pink:sample_rate=48000:duration=30:amplitude=0.6:seed=8",
        "-af", f"highpass=f=300,lowpass=f=3000,volume='{env}':eval=frame,volume=6dB", "-ac", "1", "-c:a", "pcm_s16le"])


def _images_video(s: Path, TX: dict, nom_lg, ff, medias: list, lg: str) -> None:
    extra = {} if lg == "fr" else {"langue": lg}
    # Diapositive fixe (texte de tutoriel), utilisée dans la vidéo de démonstration.
    from PIL import Image, ImageDraw, ImageFont
    dv = Path(os.environ.get("DEJAVU_DIR", Path.home() / "Library/TinyTeX/texmf-dist/fonts/truetype/public/dejavu"))
    diapo = Image.new("RGB", (1100, 780), (250, 250, 247)); d = ImageDraw.Draw(diapo)
    d.rectangle((0, 0, 1100, 90), fill=(20, 35, 60))
    d.text((36, 18), TX["titre_diapo"], font=ImageFont.truetype(str(dv / "DejaVuSans-Bold.ttf"), 46), fill="white")
    corps = ImageFont.truetype(str(dv / "DejaVuSans.ttf"), 34)
    lignes = TX["lignes"]
    for i, l in enumerate(lignes):
        d.text((50, 130 + i * 72), l, font=corps, fill=(30, 30, 30))
    d.rectangle((50, 590, 1050, 740), fill=(235, 238, 245), outline=(150, 160, 180), width=2)
    d.text((70, 610), TX["formule"][0], font=ImageFont.truetype(str(dv / "DejaVuSansMono.ttf"), 32), fill=(20, 60, 120))
    d.text((70, 670), TX["formule"][1], font=ImageFont.truetype(str(dv / "DejaVuSansMono.ttf"), 32), fill=(20, 60, 120))
    fd = s / nom_lg("demo-ch08-diapo.png"); diapo.save(fd)
    medias.append({"id": "RES-CH08-005", "fichier": fd.name, "description": "Diapositive de démonstration (texte), 1100×780",
                   "octets": fd.stat().st_size, "sha256": sha(fd), "commande": "Pillow, DejaVu Sans",
                   "licence": "CC0-1.0 (proposée)", "origine": "création originale générée localement", **extra})
    # Vidéo 1080p60 au contenu mixte : fond dégradé animé, diapositive fixe, fenêtre mobile (mire animée),
    # petit encart très détaillé (fractale). Proche d'un tutoriel, avec des zones difficiles à encoder.
    filtre = ("[0:v]format=yuv420p[g];[2:v]scale=640:360[m];[3:v]scale=480:270[f];"
              "[g][1:v]overlay=x=60:y=150[a];[a][m]overlay=x='1220+40*sin(t*1.3)':y='160+120*sin(t*0.7)'[b];"
              "[b][f]overlay=x=1280:y=700[v]")
    ff("RES-CH08-003", nom_lg("demo-ch08-1080p60-20s.mp4"),
       "Vidéo de démonstration 1920×1080, 60 i/s, 20 s, contenu mixte (diapositive fixe, fond animé, fenêtre mobile, encart détaillé)",
       ["-f", "lavfi", "-i", "gradients=size=1920x1080:rate=60:speed=0.02:seed=11", "-loop", "1", "-framerate", "60",
        "-i", str(fd), "-f", "lavfi", "-i", "testsrc2=size=640x360:rate=60", "-f", "lavfi",
        "-i", "mandelbrot=size=480x270:rate=60:end_scale=0.05", "-filter_complex", filtre, "-map", "[v]", "-t", "20",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "60"])
    # Panneau de titre (Pillow), texte de démonstration.
    police = Path(os.environ.get("DEJAVU_DIR", Path.home() / "Library/TinyTeX/texmf-dist/fonts/truetype/public/dejavu")) / "DejaVuSans-Bold.ttf"
    im = Image.new("RGBA", (1920, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((40, 22), TX["titre"], font=ImageFont.truetype(str(police), 56),
           fill=(245, 245, 245, 255))
    f = s / nom_lg("demo-ch08-titre.png"); im.save(f)
    medias.append({"id": "RES-CH08-004", "fichier": f.name, "description": "Titre de démonstration (PNG transparent 1920×110)",
                   "octets": f.stat().st_size, "sha256": sha(f), "commande": "Pillow, DejaVu Sans Bold",
                   "licence": "CC0-1.0 (proposée)", "origine": "création originale générée localement", **extra})


if __name__ == "__main__":
    main()
