# SPDX-License-Identifier: MIT
"""Shared connection for the Chapter 14 examples.

The password is read from the OBS_WS_PASSWORD variable: it is
never written in a script. Every error gives a clear message.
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
        sys.exit(f"OBS unreachable at {hote}:{port}. Is OBS "
                 "open, with its WebSocket server enabled?")
    except ErreurAuthentification as e:
        sys.exit(f"Connection refused: {e}. "
                 "Check the OBS_WS_PASSWORD variable.")
    try:
        yield obs
    except ErreurRequete as e:
        sys.exit(f"OBS rejected the request {e}")
    except ErreurConnexion:
        sys.exit("The connection to OBS was lost (OBS closed?).")
    finally:
        obs.fermer()
