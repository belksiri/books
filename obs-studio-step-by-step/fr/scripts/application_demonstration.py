#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Application à démontrer (chapitre 11, projet 3) : « Calculateur de taille d'enregistrement ».

La même application existe en page web (medias/CH11/application-demo.html), sans Python : mêmes textes, mêmes
couleurs, même disposition. Les captures du livre montrent cette fenêtre-ci, qui n'a ni barre d'adresse ni onglets.

Calcul (celui du chapitre 8) : taille = (débit vidéo + débit audio) × durée ÷ 8. Exemple : 12 min à 6 000 + 160 kb/s
→ 6 160 × 720 s ÷ 8 = 554 400 ko, soit environ 554 Mo.

Usage : python3 application_demonstration.py [--langue fr|en|de|es|nl] [--zoom 1.0] [--position 960x600+260+160]
        [--commandes]   lit des ordres sur l'entrée standard, une ligne chacun : « duree 12 », « debit 2 »,
                        « calculer », « effacer », « quitter » (utilisé pour les essais automatiques du livre)
Python 3 et son module standard tkinter suffisent ; aucune installation, aucun accès réseau.
"""
from __future__ import annotations

import argparse, queue, sys, threading
import tkinter as tk

TEXTES = {
    "fr": dict(titre="Calculateur — OBS Pas à pas", entete="Taille d'un enregistrement", duree="Durée (minutes)",
               debit="Débit vidéo", choix=["2 500 kb/s (720p)", "6 000 kb/s (1080p)", "12 000 kb/s (1080p, haute qualité)"],
               audio="Débit audio : 160 kb/s", bouton="Calculer", resultat="Taille estimée", par_min="soit {} par minute",
               vide="Indiquez une durée.", note="Estimation : débit × durée. La taille réelle varie avec le contenu de l'image.",
               mo="Mo", go="Go", sep=","),
    "en": dict(titre="Calculator — OBS Step by Step", entete="Size of a recording", duree="Duration (minutes)",
               debit="Video bitrate", choix=["2,500 kb/s (720p)", "6,000 kb/s (1080p)", "12,000 kb/s (1080p, high quality)"],
               audio="Audio bitrate: 160 kb/s", bouton="Calculate", resultat="Estimated size", par_min="that is {} per minute",
               vide="Enter a duration.", note="Estimate: bitrate × duration. The real size depends on the picture.",
               mo="MB", go="GB", sep="."),
    "de": dict(titre="Rechner — OBS Schritt für Schritt", entete="Größe einer Aufnahme", duree="Dauer (Minuten)",
               debit="Video-Bitrate", choix=["2.500 kb/s (720p)", "6.000 kb/s (1080p)", "12.000 kb/s (1080p, hohe Qualität)"],
               audio="Audio-Bitrate: 160 kb/s", bouton="Berechnen", resultat="Geschätzte Größe", par_min="also {} pro Minute",
               vide="Geben Sie eine Dauer ein.", note="Schätzung: Bitrate × Dauer. Die echte Größe hängt vom Bildinhalt ab.",
               mo="MB", go="GB", sep=","),
    "es": dict(titre="Calculadora — OBS Paso a paso", entete="Tamaño de una grabación", duree="Duración (minutos)",
               debit="Tasa de bits de vídeo", choix=["2.500 kb/s (720p)", "6.000 kb/s (1080p)", "12.000 kb/s (1080p, alta calidad)"],
               audio="Tasa de bits de audio: 160 kb/s", bouton="Calcular", resultat="Tamaño estimado", par_min="es decir, {} por minuto",
               vide="Indique una duración.", note="Estimación: tasa de bits × duración. El tamaño real depende de la imagen.",
               mo="MB", go="GB", sep=","),
    "nl": dict(titre="Rekenhulp — OBS Stap voor stap", entete="Grootte van een opname", duree="Duur (minuten)",
               debit="Videobitrate", choix=["2.500 kb/s (720p)", "6.000 kb/s (1080p)", "12.000 kb/s (1080p, hoge kwaliteit)"],
               audio="Audiobitrate: 160 kb/s", bouton="Berekenen", resultat="Geschatte grootte", par_min="dus {} per minuut",
               vide="Vul een duur in.", note="Schatting: bitrate × duur. De echte grootte hangt af van het beeld.",
               mo="MB", go="GB", sep=","),
}
DEBITS = [2500, 6000, 12000]
AUDIO = 160
BLEU, VERT, ORANGE, FOND, GRIS = "#1F4E8C", "#1B7F6B", "#C8641E", "#F4F6F9", "#5F6B7A"


def taille_mo(minutes: float, debit_video: int) -> float:
    """Taille estimée en mégaoctets (10^6 octets)."""
    return (debit_video + AUDIO) * minutes * 60 / 8 / 1000


def formater(mo: float, T: dict) -> str:
    if mo >= 1000:
        return f"{mo / 1000:.1f}".replace(".", T["sep"]) + " " + T["go"]
    return f"{mo:.0f} " + T["mo"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--langue", default="fr", choices=sorted(TEXTES))
    ap.add_argument("--zoom", type=float, default=1.0, help="agrandit tous les textes (1.0 = taille normale)")
    ap.add_argument("--position", default="960x600+260+160")
    ap.add_argument("--commandes", action="store_true")
    a = ap.parse_args()
    T = TEXTES[a.langue]; z = a.zoom
    P = lambda n: max(8, round(n * z))
    fen = tk.Tk(); fen.title(T["titre"]); fen.geometry(a.position); fen.configure(bg=FOND)
    tk.Label(fen, text=T["entete"], font=("Helvetica", P(30), "bold"), fg=BLEU, bg=FOND).pack(anchor="w", padx=P(36), pady=(P(26), P(14)))
    cadre = tk.Frame(fen, bg=FOND); cadre.pack(anchor="w", padx=P(36), fill="x")
    tk.Label(cadre, text=T["duree"], font=("Helvetica", P(20)), fg="#2B2B2B", bg=FOND).grid(row=0, column=0, sticky="w", pady=P(6))
    duree = tk.StringVar()
    champ = tk.Entry(cadre, textvariable=duree, font=("Helvetica", P(22)), width=6, justify="right", relief="solid", bd=1)
    champ.grid(row=0, column=1, sticky="w", padx=P(16))
    tk.Label(cadre, text=T["debit"], font=("Helvetica", P(20)), fg="#2B2B2B", bg=FOND).grid(row=1, column=0, sticky="nw", pady=(P(14), 0))
    debit = tk.IntVar(value=0)
    boutons = tk.Frame(cadre, bg=FOND); boutons.grid(row=1, column=1, sticky="w", padx=P(16), pady=(P(14), 0))
    for i, c in enumerate(T["choix"]):
        tk.Radiobutton(boutons, text=c, variable=debit, value=i, font=("Helvetica", P(18)), bg=FOND, anchor="w",
                       activebackground=FOND).pack(anchor="w")
    tk.Label(fen, text=T["audio"], font=("Helvetica", P(16)), fg=GRIS, bg=FOND).pack(anchor="w", padx=P(36), pady=(P(10), 0))
    res = tk.Label(fen, text=" ", font=("Helvetica", P(30), "bold"), fg=VERT, bg=FOND)
    detail = tk.Label(fen, text=" ", font=("Helvetica", P(18)), fg=GRIS, bg=FOND)

    def calculer() -> None:
        try:
            m = float(duree.get().replace(",", "."))
        except ValueError:
            res.config(text=T["vide"], fg=ORANGE); detail.config(text=" "); return
        mo = taille_mo(m, DEBITS[debit.get()])
        res.config(text=f"{T['resultat']} : {formater(mo, T)}" if a.langue == "fr" else f"{T['resultat']}: {formater(mo, T)}", fg=VERT)
        detail.config(text=T["par_min"].format(formater(taille_mo(1, DEBITS[debit.get()]), T)))

    b = tk.Button(fen, text=T["bouton"], font=("Helvetica", P(20), "bold"), command=calculer, fg=BLEU, padx=P(18), pady=P(4))
    b.pack(anchor="w", padx=P(36), pady=(P(16), P(10)))
    res.pack(anchor="w", padx=P(36)); detail.pack(anchor="w", padx=P(36))
    tk.Label(fen, text=T["note"], font=("Helvetica", P(13)), fg=GRIS, bg=FOND).pack(anchor="w", padx=P(36), side="bottom", pady=P(14))

    if a.commandes:                     # ordres lus sur l'entrée standard, exécutés dans la boucle de tkinter
        q: queue.Queue = queue.Queue()
        threading.Thread(target=lambda: [q.put(l.strip()) for l in sys.stdin], daemon=True).start()
        def frappe(texte: str, i: int = 0) -> None:        # saisie animée, comme au clavier (4 caractères par seconde)
            if i == 0:
                duree.set("")
            if i < len(texte):
                duree.set(duree.get() + texte[i]); fen.after(250, frappe, texte, i + 1)
        def lire() -> None:
            while not q.empty():
                c = q.get().split()
                if not c:
                    continue
                if c[0] == "duree":
                    frappe(c[1])
                elif c[0] == "debit":
                    debit.set(int(c[1]))
                elif c[0] == "calculer":
                    b.config(relief="sunken"); fen.after(180, lambda: (b.config(relief="raised"), calculer()))
                elif c[0] == "effacer":
                    duree.set(""); debit.set(0); res.config(text=" "); detail.config(text=" ")
                elif c[0] == "quitter":
                    fen.destroy(); return
            fen.after(100, lire)
        lire()
    fen.mainloop()


if __name__ == "__main__":
    main()
