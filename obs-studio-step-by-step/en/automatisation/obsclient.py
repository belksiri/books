# SPDX-License-Identifier: MIT
# Copyright (c) 2026 LHAS BØTI — « OBS Studio — Pas à pas »
"""Petit client obs-websocket 5 (protocole RPC 1), synchrone, pour le livre.

Une seule dépendance : websockets (BSD-3-Clause), API synchrone.
Ce n'est pas un SDK complet : il envoie des requêtes et lit leurs réponses,
ce qui suffit aux exercices du livre et à la chaîne de production.

Exemple :
    from obsclient import ClientOBS, mot_de_passe_local
    with ClientOBS(mot_de_passe=mot_de_passe_local()) as obs:
        print(obs.requete("GetVersion")["obsVersion"])

Le protocole, en bref (https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md) :
  1. le serveur envoie Hello (op 0) avec, si besoin, un défi d'authentification ;
  2. le client répond Identify (op 1) avec la preuve calculée à partir du mot de passe ;
  3. le serveur confirme par Identified (op 2) ;
  4. chaque requête (op 6) reçoit une réponse (op 7) portant le même requestId.
"""
from __future__ import annotations

import base64
import contextlib
import hashlib
import json
import os
import time
import uuid
from pathlib import Path

from websockets.exceptions import ConnectionClosed, InvalidHandshake
from websockets.sync.client import connect

__all__ = ["ClientOBS", "ErreurOBS", "ErreurConnexion", "ErreurAuthentification",
           "ErreurRequete", "DelaiDepasse", "mot_de_passe_local"]

SOUS_PROTOCOLE = "obswebsocket.json"
OP_HELLO, OP_IDENTIFY, OP_IDENTIFIED, OP_EVENT, OP_REQUEST, OP_RESPONSE = 0, 1, 2, 5, 6, 7
CODE_FERMETURE_AUTH = 4009  # WebSocketCloseCode::AuthenticationFailed


class ErreurOBS(Exception):
    """Classe de base des erreurs du client."""


class ErreurConnexion(ErreurOBS):
    """OBS est injoignable (fermé, serveur désactivé, mauvais port)."""


class ErreurAuthentification(ErreurOBS):
    """Mot de passe absent ou refusé."""


class DelaiDepasse(ErreurOBS):
    """Pas de réponse dans le délai imparti."""


class ErreurRequete(ErreurOBS):
    """OBS a répondu, mais la requête a échoué (requestStatus.result = false)."""

    def __init__(self, type_requete: str, code: int, commentaire: str | None):
        self.type_requete, self.code, self.commentaire = type_requete, code, commentaire
        super().__init__(f"{type_requete} : code {code}" + (f" — {commentaire}" if commentaire else ""))


def calculer_preuve(mot_de_passe: str, sel: str, defi: str) -> str:
    """Preuve d'authentification : base64(sha256(base64(sha256(mdp + sel)) + défi))."""
    secret = base64.b64encode(hashlib.sha256((mot_de_passe + sel).encode()).digest()).decode()
    return base64.b64encode(hashlib.sha256((secret + defi).encode()).digest()).decode()


def mot_de_passe_local(fichier: str | os.PathLike | None = None) -> str | None:
    """Lit le mot de passe sans jamais l'afficher : variable OBS_WS_PASSWORD, sinon le fichier JSON indiqué
    (clé « password »), seulement s'il est donné explicitement. Aucun fichier n'est lu par défaut."""
    if os.environ.get("OBS_WS_PASSWORD"):
        return os.environ["OBS_WS_PASSWORD"]
    if fichier and Path(fichier).exists():
        return json.loads(Path(fichier).read_text(encoding="utf-8"))["password"]
    return None


class ClientOBS:
    """Connexion à OBS par obs-websocket 5. Utilisable avec « with »."""

    def __init__(self, hote: str = "localhost", port: int = 4455, mot_de_passe: str | None = None,
                 delai: float = 10.0, abonnements: int = 0):
        self.hote, self.port, self.delai = hote, port, delai
        self.abonnements = abonnements  # événements souhaités (0 = aucun ; 4 = scènes ; 64 = sorties)
        self._mdp = mot_de_passe
        self._ws = None
        self._pile = contextlib.ExitStack()  # ferme proprement la connexion (websockets ≥ 17.1)
        self.hello: dict = {}
        self.evenements: list[dict] = []  # événements reçus pendant l'attente d'une réponse

    def __repr__(self) -> str:  # le mot de passe n'apparaît jamais
        return f"ClientOBS(hote={self.hote!r}, port={self.port}, mot_de_passe={'***' if self._mdp else None})"

    # -- connexion -----------------------------------------------------------
    def connecter(self, abonnements: int | None = None) -> "ClientOBS":
        """Ouvre la connexion et s'identifie. abonnements = masque d'événements (0 = aucun)."""
        if abonnements is None:
            abonnements = self.abonnements
        url = f"ws://{self.hote}:{self.port}"
        try:
            self._ws = self._pile.enter_context(
                connect(url, subprotocols=[SOUS_PROTOCOLE], open_timeout=self.delai, max_size=64 * 2**20))
        except (OSError, InvalidHandshake, TimeoutError, ConnectionClosed) as e:
            raise ErreurConnexion(f"OBS injoignable sur {url} ({e.__class__.__name__})") from None
        self.hello = self._recevoir(OP_HELLO)
        identify = {"rpcVersion": 1, "eventSubscriptions": abonnements}
        auth = self.hello.get("authentication")
        if auth:
            if not self._mdp:
                self.fermer()
                raise ErreurAuthentification("OBS exige un mot de passe")
            identify["authentication"] = calculer_preuve(self._mdp, auth["salt"], auth["challenge"])
        self._envoyer(OP_IDENTIFY, identify)
        try:
            self._recevoir(OP_IDENTIFIED)
        except ErreurConnexion as e:
            if getattr(e, "code", None) == CODE_FERMETURE_AUTH:
                raise ErreurAuthentification("mot de passe refusé par OBS") from None
            raise
        return self

    def fermer(self) -> None:
        try:
            self._pile.close()
        except Exception:  # connexion déjà rompue : rien à fermer
            pass
        finally:
            self._ws = None
            self._pile = contextlib.ExitStack()

    def __enter__(self) -> "ClientOBS":
        return self.connecter()

    def __exit__(self, *exc) -> None:
        self.fermer()

    # -- échanges ------------------------------------------------------------
    def _envoyer(self, op: int, d: dict) -> None:
        if self._ws is None:
            raise ErreurConnexion("client non connecté")
        try:
            self._ws.send(json.dumps({"op": op, "d": d}))
        except ConnectionClosed as e:
            raise ErreurConnexion(f"connexion fermée ({e.rcvd.code if e.rcvd else '?'})") from None

    def _recevoir(self, op_attendu: int, request_id: str | None = None) -> dict:
        limite = time.monotonic() + self.delai
        while True:
            reste = limite - time.monotonic()
            if reste <= 0:
                raise DelaiDepasse(f"aucune réponse op {op_attendu} en {self.delai} s")
            try:
                brut = self._ws.recv(timeout=reste)
            except TimeoutError:
                raise DelaiDepasse(f"aucune réponse op {op_attendu} en {self.delai} s") from None
            except ConnectionClosed as e:
                err = ErreurConnexion(f"connexion fermée par OBS (code {e.rcvd.code if e.rcvd else '?'}"
                                      f"{', ' + e.rcvd.reason if e.rcvd and e.rcvd.reason else ''})")
                err.code = e.rcvd.code if e.rcvd else None
                self._ws = None
                raise err from None
            msg = json.loads(brut)
            if msg["op"] == OP_EVENT:
                self.evenements.append(msg["d"])
                continue
            if msg["op"] == op_attendu and (request_id is None or msg["d"].get("requestId") == request_id):
                return msg["d"]

    def requete(self, type_requete: str, donnees: dict | None = None, **kw) -> dict:
        """Envoie une requête et renvoie responseData (dictionnaire, éventuellement vide).

        Les paramètres peuvent être donnés en dictionnaire ou en arguments nommés :
            obs.requete("SetCurrentProgramScene", sceneName="Intro")
        """
        rid = uuid.uuid4().hex
        d = {"requestType": type_requete, "requestId": rid}
        if donnees or kw:
            d["requestData"] = {**(donnees or {}), **kw}
        self._envoyer(OP_REQUEST, d)
        rep = self._recevoir(OP_RESPONSE, rid)
        statut = rep["requestStatus"]
        if not statut["result"]:
            raise ErreurRequete(type_requete, statut["code"], statut.get("comment"))
        return rep.get("responseData") or {}

    def ecouter(self, duree: float, types: set[str] | None = None):
        """Rend, au fil de l'eau et pendant `duree` secondes, les événements envoyés par OBS (op 5).

        Il faut s'être abonné (paramètre abonnements). Les événements arrivés pendant l'attente
        d'une réponse sont rendus en premier ; `types` filtre par eventType. S'utilise dans une
        boucle : for e in obs.ecouter(60): ...
        """
        fin = time.monotonic() + duree
        while True:
            while self.evenements:
                e = self.evenements.pop(0)
                if types is None or e["eventType"] in types:
                    yield e
            reste = fin - time.monotonic()
            if reste <= 0:
                return
            try:
                msg = json.loads(self._ws.recv(timeout=reste))
            except TimeoutError:
                return
            except ConnectionClosed:
                self._ws = None
                raise ErreurConnexion("connexion fermée par OBS pendant l'écoute") from None
            if msg["op"] == OP_EVENT:
                self.evenements.append(msg["d"])

    # -- quelques raccourcis utiles au livre ----------------------------------
    def version(self) -> dict:
        return self.requete("GetVersion")

    def scenes(self) -> list[str]:
        return [s["sceneName"] for s in reversed(self.requete("GetSceneList")["scenes"])]

    def id_element(self, scene: str, source: str) -> int:
        return self.requete("GetSceneItemId", sceneName=scene, sourceName=source)["sceneItemId"]

    def afficher(self, scene: str, source: str, visible: bool = True) -> None:
        self.requete("SetSceneItemEnabled", sceneName=scene, sceneItemId=self.id_element(scene, source),
                     sceneItemEnabled=visible)

    def attendre(self, condition, delai: float = 10.0, pas: float = 0.2) -> bool:
        """Répète condition() jusqu'à ce qu'elle soit vraie ou que le délai expire."""
        fin = time.monotonic() + delai
        while time.monotonic() < fin:
            if condition():
                return True
            time.sleep(pas)
        return False
