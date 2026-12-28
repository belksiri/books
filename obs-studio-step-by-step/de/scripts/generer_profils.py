#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Génère les profils OBS du compagnon, prêts à importer — OBS Studio, pas à pas.

Source : modeles/profils.json. Sortie : profils/<langue>/<dossier>/ avec basic.ini, et selon le profil
recordEncoder.json, streamEncoder.json et service.json. Seul le nom affiché change d'une langue à l'autre.

Aucun dossier d'enregistrement n'est écrit : OBS utilise alors son dossier par défaut (Vidéos ou Movies).
Pour imposer un dossier, utilisez installer_ressources.py --enregistrements DOSSIER.

Usage : python3 scripts/generer_profils.py [--sortie DOSSIER] [--enregistrements DOSSIER] [--langues fr en ...]
"""
from __future__ import annotations

import argparse, configparser, io, json, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
LANGUES = ["fr", "en", "de", "es", "nl"]


def charger() -> dict:
    return json.loads((RACINE / "modeles" / "profils.json").read_text(encoding="utf-8"))


def fichiers_profil(p: dict, nom: str, enregistrements: Path | None = None) -> dict[str, str]:
    """Contenu des fichiers d'un profil : {nom de fichier: texte}."""
    c = configparser.ConfigParser(interpolation=None); c.optionxform = str
    c["General"] = {"Name": nom}
    c["Output"] = {"Mode": p["mode"]}
    c["Video"] = {"BaseCX": "1920", "BaseCY": "1080", "OutputCX": str(p["sortie"][0]), "OutputCY": str(p["sortie"][1]),
                  "FPSType": "0", "FPSCommon": str(p["ips"]), "ScaleType": "bicubic"}
    c["Audio"] = {"SampleRate": "48000", "ChannelSetup": "Stereo"}
    f: dict[str, str] = {}
    if p["mode"] == "Simple":
        c["SimpleOutput"] = dict(p["simple"])
        if enregistrements:
            c["SimpleOutput"]["FilePath"] = str(enregistrements)
    else:
        e = p["enregistrement"]
        c["AdvOut"] = {"RecType": "Standard", "RecFormat2": e["format"], "RecEncoder": e["encodeur"],
                       "RecTracks": str(sum(1 << (n - 1) for n in e["pistes"])), "RecUseRescale": "false"}
        if enregistrements:
            c["AdvOut"]["RecFilePath"] = str(enregistrements)
        f["recordEncoder.json"] = json.dumps(e["reglages"])
        if "direct" in p:
            d = p["direct"]
            c["AdvOut"].update({"Encoder": d["encodeur"], "TrackIndex": "1", "Track1Bitrate": str(d["audio_kbps"]), "ApplyServiceSettings": "true"})
            f["streamEncoder.json"] = json.dumps(d["reglages"])
    if "service" in p:
        f["service.json"] = json.dumps(p["service"])
    t = io.StringIO(); c.write(t, space_around_delimiters=False)
    f["basic.ini"] = t.getvalue()
    return f


def main() -> int:
    ap = argparse.ArgumentParser(description="Génère les profils OBS du compagnon (dossiers à importer).")
    ap.add_argument("--sortie", type=Path, default=RACINE / "profils")
    ap.add_argument("--enregistrements", type=Path, default=None, help="dossier d'enregistrement à écrire dans chaque profil")
    ap.add_argument("--langues", nargs="*", default=LANGUES, choices=LANGUES)
    a = ap.parse_args()
    m = charger()
    for lg in a.langues:
        for p in m["profils"]:
            nom = f"{m['prefixe'][lg]} — {p['titre'][lg]}"
            d = a.sortie / lg / p["dossier"]; d.mkdir(parents=True, exist_ok=True)
            for n, txt in fichiers_profil(p, nom, a.enregistrements).items():
                (d / n).write_text(txt, encoding="utf-8")
        print(f"{lg} : {len(m['profils'])} profils dans {a.sortie / lg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
