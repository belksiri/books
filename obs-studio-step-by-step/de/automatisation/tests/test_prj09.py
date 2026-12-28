# SPDX-License-Identifier: MIT
"""Test du projet 9 contre un OBS réel (sauté si OBS est injoignable).

Lancement, depuis compagnon/automatisation :
    OBS_WS_PASSWORD=... python -m pytest tests -v
Prérequis : la collection du projet 9 ouverte dans OBS (collection de départ du projet 9).
Variables facultatives : PRJ09_SCRIPT (script à tester, par défaut le
corrigé), PRJ09_CONDUCTEUR (par défaut conducteur.fr.json).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from obsclient import ClientOBS, ErreurOBS  # noqa: E402

MDP = os.environ.get("OBS_WS_PASSWORD")


def joignable():
    try:
        with ClientOBS(mot_de_passe=MDP, delai=3) as obs:
            return bool(obs.requete("GetVersion"))
    except ErreurOBS:
        return False


pytestmark = pytest.mark.skipif(not joignable(), reason="OBS injoignable")
SCRIPT = Path(os.environ.get(
    "PRJ09_SCRIPT", ICI.parent / "corriges/CH14/prj09_enregistrement.py"))
CONDUCTEUR = Path(os.environ.get("PRJ09_CONDUCTEUR",
                                 ICI / "conducteur.fr.json"))


@pytest.fixture(scope="module")
def resultat(tmp_path_factory):
    rapport = tmp_path_factory.mktemp("prj09") / "rapport.json"
    env = dict(os.environ, PYTHONPATH=str(ICI))
    p = subprocess.run([sys.executable, str(SCRIPT), str(CONDUCTEUR),
                        str(rapport)], env=env, capture_output=True,
                       text=True, timeout=300)
    return p, rapport


def test_le_script_reussit(resultat):
    p, rapport = resultat
    assert p.returncode == 0, p.stderr
    assert rapport.exists()


def test_rapport_et_video_conformes(resultat):
    _, rapport = resultat
    r = json.loads(rapport.read_text(encoding="utf-8"))
    with ClientOBS(mot_de_passe=MDP) as obs:
        dossier = obs.requete("GetRecordDirectory")["recordDirectory"]
        assert not obs.requete("GetRecordStatus")["outputActive"]
    video = Path(dossier) / r["fichier"]
    assert video.exists()
    p = subprocess.run([sys.executable, str(ICI / "verifier_rapport.py"),
                        str(rapport), str(video)], capture_output=True,
                       text=True)
    assert p.returncode == 0, p.stdout


def test_programme_suit_le_conducteur(resultat):
    _, rapport = resultat
    r = json.loads(rapport.read_text(encoding="utf-8"))
    c = json.loads(CONDUCTEUR.read_text(encoding="utf-8"))
    attendu = [c["accueil"]] + [e["scene"] for e in c["plan"]]
    assert [e["scene"] for e in r["programme"]] == attendu
    prevu = c["compte"] + sum(e["duree_s"] for e in c["plan"])
    assert abs(r["duree_s"] - prevu) < 2.0
