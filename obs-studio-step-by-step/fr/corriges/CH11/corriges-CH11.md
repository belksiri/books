# Chapitre 11 — Corrigés

Corrigés de l'exercice 11.1 et du projet 3 (« Tutoriels et démonstrations logicielles »). Licence CC BY 4.0. Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Aucune mise en ligne n'a été faite.

---

## Projet 3 — Une démonstration commentée de trois minutes

**Corrigé :** la collection `collections/GROUPE-C/<langue>/PRJ-03.json` (six scènes), avec votre fenêtre choisie dans « Capture de l'application ».

**Mesure de l'auteur** (`verifier_publication.py FICHIER --duree 150 210 --chapitres-min 5`) :

```
OK   Conteneur                    .mp4
OK   Vidéo                        h264 1920×1080
OK   Images par seconde           30.00
OK   Audio                        aac 2 can.
OK   Durée                        189.7 s
OK   Images noires > 0.5 s        0
OK   Silences > 5.0 s             0
OK   Marqueurs posés              5
       16.1 s  Sans nom 1
       51.1 s  Sans nom 2
       91.1 s  Sans nom 3
      131.1 s  Sans nom 4
      176.1 s  Sans nom 5
RÉUSSI
```

| Constat | Cause probable | Correction |
|---|---|---|
| « Silences > 5.0 s » à la fin | Arrêt après la fin du commentaire | Arrêtez pendant la dernière phrase |
| « Durée » NON | Séquences trop longues ou trop courtes | Suivez le déroulé ; répétez une fois |
| Moins de 5 marqueurs | ⌥M pressé avec le calculateur au premier plan, ou format MKV | Cliquez dans OBS avant ⌥M ; MP4 hybride |
| Capture noire | Fenêtre non choisie | Propriétés de « Capture de l'application » |

---

## Exercice 11.1 — Le contrôle avant publication

**Fichier fautif de l'auteur** (MKV, 5 s de noir, commentaire coupé, 30 s) :

```
NON  Conteneur                    .mkv
OK   Vidéo                        h264 1920×1080
OK   Images par seconde           30.00
OK   Audio                        aac 2 can.
NON  Durée                        30.6 s
NON  Images noires > 0.5 s        1 : 0.0–5.3 s
NON  Silences > 5.0 s             1 : 0.0 s
NON  Marqueurs posés              0
À REVOIR
```

**Liste de contrôle remplie pour le projet de l'auteur :** données personnelles : aucune (fenêtre seule, données fictives) ; son : commentaire présent de bout en bout, −17 LUFS ; lisibilité : texte de 16 pt et plus lisible en 480p (mesure du chapitre) ; début et fin : accueil de 16 s, fin de 14 s, pas de noir ; chapitres : cinq, un par séquence, à renommer sur la plateforme ; fichier : RÉUSSI.
