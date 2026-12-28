#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fenêtre de démonstration à capturer (chapitres 3 et suivants) : rien de personnel à l'écran.

Une petite application fictive, « Liste de tâches », dont l'horloge et la barre de progression
bougent chaque seconde : un enregistrement montre donc un mouvement visible. Facultatif : vous pouvez
capturer n'importe quelle autre fenêtre de votre ordinateur.

Usage : python3 fenetre_demonstration.py [--langue fr|en|de|es|nl] [--duree SECONDES]
Python 3 et son module standard tkinter suffisent ; aucune installation.
"""
from __future__ import annotations

import argparse, time
import tkinter as tk

TEXTES = {
    "fr": ("Démonstration — OBS Pas à pas", "Liste de tâches", ["Préparer la scène", "Vérifier le son",
           "Lancer l'enregistrement", "Contrôler le fichier"], "Progression"),
    "en": ("Demo — OBS Step by Step", "Task list", ["Prepare the scene", "Check the sound",
           "Start recording", "Check the file"], "Progress"),
    "de": ("Demo — OBS Schritt für Schritt", "Aufgabenliste", ["Szene vorbereiten", "Ton prüfen",
           "Aufnahme starten", "Datei prüfen"], "Fortschritt"),
    "es": ("Demostración — OBS Paso a paso", "Lista de tareas", ["Preparar la escena", "Comprobar el sonido",
           "Iniciar la grabación", "Comprobar el archivo"], "Progreso"),
    "nl": ("Demo — OBS Stap voor stap", "Takenlijst", ["Scène voorbereiden", "Geluid controleren",
           "Opname starten", "Bestand controleren"], "Voortgang"),
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--langue", default="fr", choices=sorted(TEXTES))
    ap.add_argument("--duree", type=float, default=0, help="fermeture automatique après N secondes (0 = jamais)")
    ap.add_argument("--position", default="900x560+260+160")
    a = ap.parse_args()
    titre, entete, taches, prog = TEXTES[a.langue]
    fen = tk.Tk(); fen.title(titre); fen.geometry(a.position); fen.configure(bg="#F4F6F9")
    tk.Label(fen, text=entete, font=("Helvetica", 30, "bold"), fg="#1F4E8C", bg="#F4F6F9").pack(anchor="w", padx=36, pady=(28, 10))
    lignes = []
    for t in taches:
        l = tk.Label(fen, text="○  " + t, font=("Helvetica", 22), fg="#2B2B2B", bg="#F4F6F9")
        l.pack(anchor="w", padx=48, pady=4); lignes.append((l, t))
    tk.Label(fen, text=prog, font=("Helvetica", 16), fg="#5F6B7A", bg="#F4F6F9").pack(anchor="w", padx=36, pady=(24, 2))
    barre = tk.Canvas(fen, width=820, height=26, bg="#DDE3EA", highlightthickness=0); barre.pack(anchor="w", padx=36)
    horloge = tk.Label(fen, font=("Menlo", 20), fg="#C8641E", bg="#F4F6F9"); horloge.pack(anchor="e", padx=36, pady=16)
    debut = time.monotonic()

    def maj() -> None:
        s = time.monotonic() - debut
        horloge.config(text=f"{int(s) // 60:02d}:{int(s) % 60:02d}")
        n = int(s // 5) % (len(taches) + 1)
        for i, (l, t) in enumerate(lignes):
            l.config(text=("●  " if i < n else "○  ") + t, fg="#1B7F6B" if i < n else "#2B2B2B")
        barre.delete("all"); barre.create_rectangle(0, 0, 820 * ((s % 20) / 20), 26, fill="#1B7F6B", width=0)
        if a.duree and s > a.duree:
            fen.destroy(); return
        fen.after(250, maj)

    maj(); fen.mainloop()


if __name__ == "__main__":
    main()
