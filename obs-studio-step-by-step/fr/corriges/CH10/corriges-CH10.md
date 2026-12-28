# Chapitre 10 — Corrigés

Corrigés des exercices 10.1 et 10.2 (« Transitions, mode studio et réalisation »). Licence CC BY 4.0. Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Exercice 10.1 — Réaliser une séquence au clavier

**Raccourcis attendus :** dans Paramètres › Raccourcis clavier, filtre « Passer à la scène » : Plan 1 = ⌥1, Plan 2 = ⌥2, … Plan 5 = ⌥5. Sur un clavier AZERTY, OBS affiche ⌥&, ⌥É, ⌥", ⌥', ⌥( : c'est normal.

**Mesure de l'auteur** (`verifier_sequence.py FICHIER --ordre 1 3 2 5 4`) :

```
plan 1      0.0 s →    4.1 s   (4.2 s)
plan 3      4.5 s →    8.2 s   (3.8 s)
plan 2      8.6 s →   12.4 s   (3.9 s)
plan 5     12.7 s →   16.5 s   (3.9 s)
plan 4     16.8 s →   20.8 s   (4.1 s)
Ordre vu      : 1 3 2 5 4
Ordre imposé  : 1 3 2 5 4
RÉUSSI
```

Les 0,3 à 0,4 s entre deux plans sont le fondu de 300 ms.

| Constat | Cause probable | Correction |
|---|---|---|
| Une touche ne fait rien (Mac) | OBS n'était pas l'application active | Cliquez dans OBS avant de commencer ; ou accordez la surveillance de l'entrée |
| « Plans trop courts » | Deux touches trop rapprochées | Comptez jusqu'à quatre entre deux touches |
| Ordre vu différent | Mauvaise touche, ou raccourci attribué à la mauvaise scène | Relisez la page Raccourcis clavier |
| Le premier plan vu n'est pas 1 | Enregistrement démarré sur une autre scène | Cliquez sur « Plan 1 » avant de démarrer |

---

## Exercice 10.2 — Préparer dans la vue multiple

Avant le clic sur « Transition » : aperçu (en haut à gauche) = Plan 4 ; programme (en haut à droite) = l'ancienne scène, dont la vignette est entourée de rouge. Après : programme = Plan 4, vignette de Plan 4 entourée de rouge ; l'aperçu reprend l'ancienne scène (échange). Si le clic sur la vignette change directement le programme, le mode studio n'était pas activé.
