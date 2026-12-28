# SPDX-License-Identifier: MIT
"""Connexion commune aux exemples du chapitre 14.

Le mot de passe est lu dans la variable OBS_WS_PASSWORD : il n'est
jamais écrit dans un script. Chaque erreur donne un message clair.
"""
import os
import sys
from contextlib import contextmanager

from obsclient import (ClientOBS, ErreurAuthentification,
                       ErreurConnexion, ErreurRequete)


@contextmanager
def connecter(abonnements=0):
    hote = os.environ.get("OBS_WS_HOST", "localhost")
    port = int(os.environ.get("OBS_WS_PORT", "4455"))
    mdp = os.environ.get("OBS_WS_PASSWORD")
    obs = ClientOBS(hote, port, mdp, abonnements=abonnements)
    try:
        obs.connecter()
    except ErreurConnexion:
        sys.exit(f"OBS injoignable sur {hote}:{port}. OBS est-il "
                 "ouvert, et son serveur WebSocket activé ?")
    except ErreurAuthentification as e:
        sys.exit(f"Connexion refusée : {e}. "
                 "Vérifiez la variable OBS_WS_PASSWORD.")
    try:
        yield obs
    except ErreurRequete as e:
        sys.exit(f"OBS a refusé la requête {e}")
    except ErreurConnexion:
        sys.exit("La connexion à OBS a été coupée (OBS fermé ?).")
    finally:
        obs.fermer()
