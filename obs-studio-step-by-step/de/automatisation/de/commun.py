# SPDX-License-Identifier: MIT
"""Gemeinsame Verbindung für die Beispiele aus Kapitel 14.

Das Passwort wird aus der Variable OBS_WS_PASSWORD gelesen: Es steht
nie in einem Skript. Jeder Fehler liefert eine klare Meldung.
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
        sys.exit(f"OBS nicht erreichbar unter {hote}:{port}. Ist OBS "
                 "geöffnet und sein WebSocket-Server aktiviert?")
    except ErreurAuthentification as e:
        sys.exit(f"Verbindung abgelehnt: {e}. "
                 "Prüfen Sie die Variable OBS_WS_PASSWORD.")
    try:
        yield obs
    except ErreurRequete as e:
        sys.exit(f"OBS hat eine Anfrage abgelehnt: {e}")
    except ErreurConnexion:
        sys.exit("Verbindung zu OBS unterbrochen (OBS geschlossen?).")
    finally:
        obs.fermer()
