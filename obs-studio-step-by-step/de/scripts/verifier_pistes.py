#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérificateur du projet « pistes séparées » (chapitre 8) — OBS Studio, pas à pas.

Contrôle un enregistrement qui doit contenir trois pistes audio :
  piste 1 = mixage complet ; piste 2 = voix seule ; piste 3 = musique (ou son du système) seule.

Critères :
  1. le fichier est lisible et contient une piste vidéo ;
  2. il contient au moins 3 pistes audio ;
  3. chacune des 3 premières pistes est audible (niveau moyen RMS au-dessus de -50 dBFS) ;
  4. les pistes 2 et 3 sont différentes (niveaux RMS écartés d'au moins 1 dB, ou corrélation faible) ;
  5. la piste 1 (mixage) n'est pas plus faible que la plus forte des pistes 2 et 3 (tolérance 1 dB).

Prérequis : Python 3.9 ou plus récent ; FFmpeg (commandes « ffprobe » et « ffmpeg ») accessible dans le terminal.
Usage :   python3 verifier_pistes.py MON-ENREGISTREMENT.mkv
Résultat : un tableau par piste, puis « RÉUSSI » (code 0) ou « À REVOIR » (code 1) avec la raison.
"""
# Langue des messages : --langue fr (défaut), en ou de ; sinon la variable OBS_PAS_A_PAS_LANGUE.
# (Indiqué ici et non dans la docstring : en français, l'aide affichée reste celle d'avant la localisation.)
from __future__ import annotations

import json, os, re, shutil, subprocess, sys
from pathlib import Path

SEUIL_SILENCE_DB = -50.0
ECART_MIN_DB = 1.0

# Aide (--help) dans les autres langues ; en français, c'est la docstring du module.
AIDE = {
    "en": """Checker for the “separate tracks” project (chapter 8) — OBS Studio, Step by Step.

Checks a recording that must contain three audio tracks:
  track 1 = full mix; track 2 = voice only; track 3 = music (or system sound) only.

Criteria:
  1. the file is readable and contains a video track;
  2. it contains at least 3 audio tracks;
  3. each of the first 3 tracks is audible (average RMS level above -50 dBFS);
  4. tracks 2 and 3 differ (RMS levels at least 1 dB apart, or low correlation);
  5. track 1 (mix) is not quieter than the louder of tracks 2 and 3 (1 dB tolerance).

Requirements: Python 3.9 or later; FFmpeg (the “ffprobe” and “ffmpeg” commands) available in the terminal.
Usage:    python3 verifier_pistes.py MY-RECORDING.mkv [--langue en]
Result: a table per track, then “PASSED” (code 0) or “NEEDS REVIEW” (code 1) with the reason.
Language of the messages: --langue fr (default), en or de; otherwise the OBS_PAS_A_PAS_LANGUE variable.
""",
    "de": """Prüfskript für das Projekt „getrennte Spuren“ (Kapitel 8) — OBS Studio, Schritt für Schritt.

Prüft eine Aufnahme, die drei Audiospuren enthalten muss:
  Spur 1 = vollständige Mischung; Spur 2 = nur Stimme; Spur 3 = nur Musik (oder Systemton).

Kriterien:
  1. Die Datei ist lesbar und enthält eine Videospur;
  2. sie enthält mindestens 3 Audiospuren;
  3. jede der ersten 3 Spuren ist hörbar (mittlerer RMS-Pegel über -50 dBFS);
  4. die Spuren 2 und 3 unterscheiden sich (RMS-Pegel mindestens 1 dB auseinander oder geringe Korrelation);
  5. Spur 1 (Mischung) ist nicht leiser als die lautere der Spuren 2 und 3 (Toleranz 1 dB).

Voraussetzungen: Python 3.9 oder neuer; FFmpeg (Befehle „ffprobe“ und „ffmpeg“) im Terminal verfügbar.
Aufruf:   python3 verifier_pistes.py MEINE-AUFNAHME.mkv [--langue de]
Ergebnis: eine Tabelle pro Spur, dann „BESTANDEN“ (Code 0) oder „PRÜFEN“ (Code 1) mit dem Grund.
Sprache der Meldungen: --langue fr (Standard), en oder de; sonst die Variable OBS_PAS_A_PAS_LANGUE.
""",
}

# Messages affichés, par langue (les codes de sortie ne changent pas).
MESSAGES = {
    "fr": {"introuvable": "Fichier introuvable : {}",
           "outil": "La commande « {} » est introuvable : installez FFmpeg (voir LISEZMOI du compagnon).",
           "illisible": "À REVOIR : le fichier est illisible (enregistrement interrompu ?).",
           "fichier": "Fichier : {}  |  conteneur : {}  |  durée : {:.1f} s",
           "nombre": "Pistes vidéo : {}  |  pistes audio : {}",
           "sans_video": "aucune piste vidéo",
           "trop_peu": "{} piste(s) audio au lieu de 3 : vérifiez « Piste audio » (1, 2 et 3 cochées) "
                       "dans Paramètres > Sortie > Enregistrement (mode de sortie Avancé)",
           "noms": ["mixage", "voix", "musique"], "audible": "audible", "silencieuse": "SILENCIEUSE",
           "piste": "  piste {} ({:8}) codec {:5}  niveau RMS {} dBFS  → {}",
           "muette": "piste {} silencieuse : la source « {} » est-elle affectée à cette piste "
                     "(Propriétés audio avancées, colonne Pistes) ?",
           "identiques": "les pistes 2 et 3 semblent identiques : chaque source doit aller sur sa propre piste",
           "faible": "la piste 1 est plus faible qu'une piste isolée : toutes les sources doivent aussi aller sur la piste 1",
           "correlation": "  corrélation pistes 2 et 3 : {}",
           "a_revoir": "À REVOIR :", "reussi": "RÉUSSI : trois pistes audibles et distinctes."},
    "en": {"introuvable": "File not found: {}",
           "outil": "The “{}” command was not found: install FFmpeg (see README.md in the companion files).",
           "illisible": "NEEDS REVIEW: the file is unreadable (interrupted recording?).",
           "fichier": "File: {}  |  container: {}  |  duration: {:.1f} s",
           "nombre": "Video tracks: {}  |  audio tracks: {}",
           "sans_video": "no video track",
           "trop_peu": "{} audio track(s) instead of 3: check “Audio Track” (1, 2 and 3 ticked) "
                       "in Settings > Output > Recording (Advanced output mode)",
           "noms": ["mix", "voice", "music"], "audible": "audible", "silencieuse": "SILENT",
           "piste": "  track {} ({:8}) codec {:5}  RMS level {} dBFS  → {}",
           "muette": "track {} is silent: is the “{}” source assigned to this track "
                     "(Advanced Audio Properties, Tracks column)?",
           "identiques": "tracks 2 and 3 look identical: each source must go to its own track",
           "faible": "track 1 is quieter than an isolated track: every source must also go to track 1",
           "correlation": "  correlation of tracks 2 and 3: {}",
           "a_revoir": "NEEDS REVIEW:", "reussi": "PASSED: three audible, distinct tracks."},
    "de": {"introuvable": "Datei nicht gefunden: {}",
           "outil": "Der Befehl „{}“ wurde nicht gefunden: Installieren Sie FFmpeg (siehe LISEZMOI.md im Begleitmaterial).",
           "illisible": "PRÜFEN: Die Datei ist nicht lesbar (Aufnahme unterbrochen?).",
           "fichier": "Datei: {}  |  Container: {}  |  Dauer: {:.1f} s",
           "nombre": "Videospuren: {}  |  Audiospuren: {}",
           "sans_video": "keine Videospur",
           "trop_peu": "{} Audiospur(en) statt 3: Prüfen Sie „Audiospur“ (1, 2 und 3 aktiviert) "
                       "unter Einstellungen > Ausgabe > Aufnahme (Ausgabemodus Erweitert)",
           "noms": ["Mischung", "Stimme", "Musik"], "audible": "hörbar", "silencieuse": "STUMM",
           "piste": "  Spur {} ({:8}) Codec {:5}  RMS-Pegel {} dBFS  → {}",
           "muette": "Spur {} ist stumm: Ist die Quelle „{}“ dieser Spur zugewiesen "
                     "(Erweiterte Audioeigenschaften, Spalte Spuren)?",
           "identiques": "Die Spuren 2 und 3 scheinen identisch: Jede Quelle muss auf eine eigene Spur",
           "faible": "Spur 1 ist leiser als eine Einzelspur: Alle Quellen müssen auch auf Spur 1",
           "correlation": "  Korrelation der Spuren 2 und 3: {}",
           "a_revoir": "PRÜFEN:", "reussi": "BESTANDEN: drei hörbare, verschiedene Spuren."},
}

LANGUES = ("fr", "en", "de")


def langue_messages() -> str:
    """Langue des messages : option --langue fr|en|de, sinon variable OBS_PAS_A_PAS_LANGUE, sinon fr."""
    args = sys.argv[1:]
    for i, x in enumerate(args):
        if x.startswith("--langue="):
            return x.split("=", 1)[1] if x.split("=", 1)[1] in LANGUES else "fr"
        if x == "--langue" and i + 1 < len(args):
            return args[i + 1] if args[i + 1] in LANGUES else "fr"
    lg = os.environ.get("OBS_PAS_A_PAS_LANGUE", "").strip().lower()[:2]
    return lg if lg in LANGUES else "fr"


def sans_langue(args: list[str]) -> list[str]:
    """Les arguments sans l'option --langue (et sa valeur)."""
    out, i = [], 0
    while i < len(args):
        if args[i] == "--langue":
            i += 2; continue
        if not args[i].startswith("--langue="):
            out.append(args[i])
        i += 1
    return out


def executer(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def niveau_rms(fichier: Path, piste: int) -> float | None:
    """Niveau RMS global (dBFS) de la piste audio n° piste (0 = première)."""
    r = executer(["ffmpeg", "-hide_banner", "-nostats", "-i", str(fichier), "-map", f"0:a:{piste}",
                  "-af", "astats=measure_perchannel=none:measure_overall=RMS_level", "-vn", "-f", "null", "-"])
    m = re.findall(r"RMS level dB:\s*(-?[\d.]+|-inf)", r.stderr)
    if not m:
        return None
    return float("-inf") if m[-1] == "-inf" else float(m[-1])


def correlation(fichier: Path, a: int, b: int) -> float | None:
    """Corrélation des deux pistes (mono, 8 kHz, 20 premières secondes). Sans bibliothèque externe."""
    def echantillons(p):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(fichier), "-map", f"0:a:{p}", "-t", "20", "-ac", "1",
                            "-ar", "8000", "-f", "s16le", "-"], capture_output=True)
        d = r.stdout
        return [int.from_bytes(d[i:i + 2], "little", signed=True) for i in range(0, len(d) - 1, 2)]
    x, y = echantillons(a), echantillons(b)
    n = min(len(x), len(y))
    if n < 1000:
        return None
    x, y = x[:n], y[:n]
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((u - mx) * (v - my) for u, v in zip(x, y))
    sxx = sum((u - mx) ** 2 for u in x); syy = sum((v - my) ** 2 for v in y)
    return sxy / (sxx * syy) ** 0.5 if sxx and syy else None


def main() -> int:
    lg = langue_messages(); T = MESSAGES[lg]
    args = sans_langue(sys.argv[1:])
    if len(args) != 1 or args[0] in ("-h", "--help"):
        print(AIDE.get(lg, __doc__)); return 0 if args in (["-h"], ["--help"]) else 2
    f = Path(args[0])
    if not f.exists():
        print(T["introuvable"].format(f)); return 2
    for outil in ("ffprobe", "ffmpeg"):
        if not shutil.which(outil):
            print(T["outil"].format(outil)); return 2
    r = executer(["ffprobe", "-v", "error", "-show_entries", "stream=index,codec_type,codec_name:format=format_name,duration",
                  "-of", "json", str(f)])
    try:
        info = json.loads(r.stdout)
        flux = info["streams"]
    except (json.JSONDecodeError, KeyError):
        print(T["illisible"]); return 1
    video = [s for s in flux if s["codec_type"] == "video"]
    audio = [s for s in flux if s["codec_type"] == "audio"]
    print(T["fichier"].format(f.name, info['format']['format_name'], float(info['format']['duration'])))
    print(T["nombre"].format(len(video), len(audio)))
    problemes = []
    if not video:
        problemes.append(T["sans_video"])
    if len(audio) < 3:
        problemes.append(T["trop_peu"].format(len(audio)))
    noms = T["noms"]
    niveaux = []
    for i in range(min(3, len(audio))):
        n = niveau_rms(f, i)
        niveaux.append(n)
        audible = n is not None and n > SEUIL_SILENCE_DB
        etat = T["audible"] if audible else T["silencieuse"]
        print(T["piste"].format(i + 1, noms[i], audio[i]['codec_name'], n if n is None else round(n, 1), etat))
        if not audible:
            problemes.append(T["muette"].format(i + 1, noms[i]))
    if len(niveaux) == 3 and None not in niveaux and not problemes:
        c = correlation(f, 1, 2)
        if abs(niveaux[1] - niveaux[2]) < ECART_MIN_DB and (c is None or c > 0.9):
            problemes.append(T["identiques"])
        if niveaux[0] + ECART_MIN_DB < max(niveaux[1], niveaux[2]):
            problemes.append(T["faible"])
        print(T["correlation"].format(c if c is None else round(c, 2)))
    if problemes:
        print(T["a_revoir"]); [print("  - " + p) for p in problemes]
        return 1
    print(T["reussi"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
