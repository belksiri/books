# SPDX-License-Identifier: MIT
# Copyright (c) 2026 LHAS BØTI — „OBS Studio — Schritt für Schritt“
"""Kleiner obs-websocket-5-Client (RPC-Protokoll 1), synchron, für das Buch.

Eine einzige Abhängigkeit: websockets (BSD-3-Clause), synchrone API.
Kein vollständiges SDK: Er sendet Anfragen und liest ihre Antworten,
was für die Übungen des Buchs und seine Produktionskette genügt.

Beispiel:
    from obsclient import ClientOBS, mot_de_passe_local
    with ClientOBS(mot_de_passe=mot_de_passe_local()) as obs:
        print(obs.requete("GetVersion")["obsVersion"])

Das Protokoll in Kürze (https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md) :
  1. Der Server sendet Hello (op 0), bei Bedarf mit einer Authentifizierungs-Challenge;
  2. der Client antwortet mit Identify (op 1) und dem aus dem Passwort berechneten Nachweis;
  3. der Server bestätigt mit Identified (op 2);
  4. jede Anfrage (op 6) erhält eine Antwort (op 7) mit derselben requestId.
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
    """Basisklasse der Fehler des Clients."""


class ErreurConnexion(ErreurOBS):
    """OBS nicht erreichbar (geschlossen, Server aus, falscher Port)."""


class ErreurAuthentification(ErreurOBS):
    """Passwort fehlt oder wurde abgelehnt."""


class DelaiDepasse(ErreurOBS):
    """Keine Antwort innerhalb der Frist."""


class ErreurRequete(ErreurOBS):
    """OBS hat geantwortet, aber die Anfrage ist fehlgeschlagen (requestStatus.result = false)."""

    def __init__(self, type_requete: str, code: int, commentaire: str | None):
        self.type_requete, self.code, self.commentaire = type_requete, code, commentaire
        super().__init__(f"{type_requete}: Code {code}" + (f" — {commentaire}" if commentaire else ""))


def calculer_preuve(mot_de_passe: str, sel: str, defi: str) -> str:
    """Authentifizierungsnachweis: base64(sha256(base64(sha256(Passwort + Salt)) + Challenge))."""
    secret = base64.b64encode(hashlib.sha256((mot_de_passe + sel).encode()).digest()).decode()
    return base64.b64encode(hashlib.sha256((secret + defi).encode()).digest()).decode()


def mot_de_passe_local(fichier: str | os.PathLike | None = None) -> str | None:
    """Liest das Passwort, ohne es je anzuzeigen: Variable OBS_WS_PASSWORD, sonst die angegebene JSON-Datei
    (Schlüssel „password“), nur wenn sie ausdrücklich angegeben ist. Standardmäßig wird keine Datei gelesen."""
    if os.environ.get("OBS_WS_PASSWORD"):
        return os.environ["OBS_WS_PASSWORD"]
    if fichier and Path(fichier).exists():
        return json.loads(Path(fichier).read_text(encoding="utf-8"))["password"]
    return None


class ClientOBS:
    """Verbindung zu OBS über obs-websocket 5. Mit „with“ verwendbar."""

    def __init__(self, hote: str = "localhost", port: int = 4455, mot_de_passe: str | None = None,
                 delai: float = 10.0, abonnements: int = 0):
        self.hote, self.port, self.delai = hote, port, delai
        self.abonnements = abonnements  # gewünschte Ereignisse (0 = keine; 4 = Szenen; 64 = Ausgaben)
        self._mdp = mot_de_passe
        self._ws = None
        self._pile = contextlib.ExitStack()  # schließt die Verbindung sauber (websockets ≥ 17.1)
        self.hello: dict = {}
        self.evenements: list[dict] = []  # Ereignisse, die beim Warten auf eine Antwort eintreffen

    def __repr__(self) -> str:  # das Passwort erscheint nie
        return f"ClientOBS(hote={self.hote!r}, port={self.port}, mot_de_passe={'***' if self._mdp else None})"

    # -- Verbindung ----------------------------------------------------------
    def connecter(self, abonnements: int | None = None) -> "ClientOBS":
        """Öffnet die Verbindung und identifiziert sich. abonnements = Ereignismaske (0 = keine)."""
        if abonnements is None:
            abonnements = self.abonnements
        url = f"ws://{self.hote}:{self.port}"
        try:
            self._ws = self._pile.enter_context(
                connect(url, subprotocols=[SOUS_PROTOCOLE], open_timeout=self.delai, max_size=64 * 2**20))
        except (OSError, InvalidHandshake, TimeoutError, ConnectionClosed) as e:
            raise ErreurConnexion(f"OBS nicht erreichbar unter {url} ({e.__class__.__name__})") from None
        self.hello = self._recevoir(OP_HELLO)
        identify = {"rpcVersion": 1, "eventSubscriptions": abonnements}
        auth = self.hello.get("authentication")
        if auth:
            if not self._mdp:
                self.fermer()
                raise ErreurAuthentification("OBS verlangt ein Passwort")
            identify["authentication"] = calculer_preuve(self._mdp, auth["salt"], auth["challenge"])
        self._envoyer(OP_IDENTIFY, identify)
        try:
            self._recevoir(OP_IDENTIFIED)
        except ErreurConnexion as e:
            if getattr(e, "code", None) == CODE_FERMETURE_AUTH:
                raise ErreurAuthentification("Passwort von OBS abgelehnt") from None
            raise
        return self

    def fermer(self) -> None:
        try:
            self._pile.close()
        except Exception:  # Verbindung schon getrennt: nichts zu tun
            pass
        finally:
            self._ws = None
            self._pile = contextlib.ExitStack()

    def __enter__(self) -> "ClientOBS":
        return self.connecter()

    def __exit__(self, *exc) -> None:
        self.fermer()

    # -- Austausch -----------------------------------------------------------
    def _envoyer(self, op: int, d: dict) -> None:
        if self._ws is None:
            raise ErreurConnexion("Client nicht verbunden")
        try:
            self._ws.send(json.dumps({"op": op, "d": d}))
        except ConnectionClosed as e:
            raise ErreurConnexion(f"Verbindung geschlossen ({e.rcvd.code if e.rcvd else '?'})") from None

    def _recevoir(self, op_attendu: int, request_id: str | None = None) -> dict:
        limite = time.monotonic() + self.delai
        while True:
            reste = limite - time.monotonic()
            if reste <= 0:
                raise DelaiDepasse(f"keine Antwort op {op_attendu} innerhalb von {self.delai} s")
            try:
                brut = self._ws.recv(timeout=reste)
            except TimeoutError:
                raise DelaiDepasse(f"keine Antwort op {op_attendu} innerhalb von {self.delai} s") from None
            except ConnectionClosed as e:
                err = ErreurConnexion(f"Verbindung von OBS geschlossen (Code {e.rcvd.code if e.rcvd else '?'}"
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
        """Sendet eine Anfrage und gibt responseData zurück (ein Wörterbuch, eventuell leer).

        Die Parameter können als Wörterbuch oder als benannte Argumente übergeben werden:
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
        """Liefert laufend, `duree` Sekunden lang, die von OBS gesendeten Ereignisse (op 5).

        Sie müssen sich angemeldet haben (Parameter abonnements). Ereignisse, die beim Warten
        auf eine Antwort eintrafen, kommen zuerst; `types` filtert nach eventType. Verwendung
        in einer Schleife: for e in obs.ecouter(60): ...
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
                raise ErreurConnexion("Verbindung von OBS beim Empfang von Ereignissen geschlossen") from None
            if msg["op"] == OP_EVENT:
                self.evenements.append(msg["d"])

    # -- einige nützliche Abkürzungen für das Buch ---------------------------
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
        """Wiederholt condition(), bis sie wahr ist oder die Frist abläuft."""
        fin = time.monotonic() + delai
        while time.monotonic() < fin:
            if condition():
                return True
            time.sleep(pas)
        return False
