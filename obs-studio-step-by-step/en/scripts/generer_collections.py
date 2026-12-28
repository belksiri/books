#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Génère les collections de scènes du compagnon, une par langue, depuis un modèle unique.

Modèle : compagnon/modeles/<NOM>.modele.json (jetons @@cle@@ pour les noms pédagogiques, @@MEDIAS@@ pour
le dossier des médias). Chaînes : compagnon/chaines/<CHAPITRE>.<langue>.json.
Sortie : compagnon/collections/<CHAPITRE>/<langue>/<NOM>.json, où @@MEDIAS@@ reste un jeton : le script
installer_ressources.py le remplace par le dossier réel du lecteur (aucun chemin personnel dans le dépôt).

Contrôles : JSON valide ; aucun jeton de nom restant ; aucun chemin personnel ; aucun identifiant de
périphérique ; aucun secret (clés « key », « password », « token »…).

Usage : python3 compagnon/scripts/generer_collections.py CH08 CH08-Demo [--medias DOSSIER] [--sortie DOSSIER]
        (--medias : remplace @@MEDIAS@@, pour installer directement une collection dans OBS)
"""
from __future__ import annotations

import argparse, json, re, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
INTERDITS = re.compile(r'"(stream_key|key|password|server_password|auth|token|device_id|device)"\s*:\s*"[^"@]+"')


def generer(chapitre: str, nom: str, langue: str, medias: str | None = None) -> tuple[str, dict]:
    modele = (RACINE / "modeles" / f"{nom}.modele.json").read_text(encoding="utf-8")
    chaines = json.loads((RACINE / "chaines" / f"{chapitre}.{langue}.json").read_text(encoding="utf-8"))
    txt = modele
    for cle, val in chaines.items():
        if not cle.startswith("_"):
            txt = txt.replace(f"@@{cle}@@", json.dumps(val, ensure_ascii=False)[1:-1])
    # Libellés propres à OBS (transitions…) : figés dans les chaînes (« obs:… ») par --figer, depuis les fichiers
    # de langue d'OBS 33.0.3 ; jamais traduits à la main. Le lecteur n'a besoin ni d'OBS ni du dossier outils/.
    for jeton, cle in set(re.findall(r'(@@obs:([A-Za-z0-9_.:\-]+)@@)', txt)):
        if f"obs:{cle}" in chaines:
            txt = txt.replace(jeton, chaines[f"obs:{cle}"])
    if medias:
        txt = txt.replace("@@MEDIAS@@", medias)
    restants = sorted(set(re.findall(r"@@[a-z_]+@@|@@obs:[^@]+@@", txt)))
    controle = {"json_valide": bool(json.loads(txt)), "jetons_restants": restants,
                "chemin_personnel": bool(re.search(r"/Users/(?!Shared/)[^/\"]+|/home/[^/\"]+|[A-Za-z]:\\\\Users", txt)) and not medias,
                "secrets_ou_peripheriques": INTERDITS.findall(txt)}
    return txt, controle


def figer(chapitre: str, nom: str) -> None:
    """Côté auteur : résout les jetons @@obs:…@@ du modèle avec outils/libelles_obs.py et les inscrit dans chaque
    fichier de chaînes sous la clé « obs:… » (valeur exacte du .ini de la version gelée d'OBS)."""
    sys.path.insert(0, str(RACINE.parent / "outils"))
    from libelles_obs import libelle
    cles = sorted(set(re.findall(r'@@obs:([A-Za-z0-9_.:\-]+)@@', (RACINE / "modeles" / f"{nom}.modele.json").read_text(encoding="utf-8"))))
    for p in sorted((RACINE / "chaines").glob(f"{chapitre}.*.json")):
        lg = p.name.split(".")[1]; d = json.loads(p.read_text(encoding="utf-8"))
        for c in cles:
            d[f"obs:{c}"] = libelle(c, lg)
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(lg, {c: d[f"obs:{c}"] for c in cles})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("chapitre"); ap.add_argument("nom")
    ap.add_argument("--langues", nargs="*")
    ap.add_argument("--medias"); ap.add_argument("--sortie", type=Path)
    ap.add_argument("--figer", action="store_true", help="(auteur) inscrit dans les chaînes les libellés d'OBS lus dans les .ini")
    a = ap.parse_args()
    if a.figer:
        figer(a.chapitre, a.nom); return
    langues = a.langues or sorted(p.name.split(".")[1] for p in (RACINE / "chaines").glob(f"{a.chapitre}.*.json"))
    bilan = {}
    for lg in langues:
        txt, c = generer(a.chapitre, a.nom, lg, a.medias)
        d = a.sortie or RACINE / "collections" / a.chapitre / lg
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{a.nom}.json").write_text(txt, encoding="utf-8")
        ok = c["json_valide"] and not c["jetons_restants"] and not c["chemin_personnel"] and not c["secrets_ou_peripheriques"]
        bilan[lg] = {"fichier": str((d / f"{a.nom}.json").relative_to(RACINE.parent)) if RACINE.parent in d.parents else str(d),
                     "conforme": ok, **c}
    print(json.dumps(bilan, ensure_ascii=False, indent=2))
    if not all(b["conforme"] for b in bilan.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
