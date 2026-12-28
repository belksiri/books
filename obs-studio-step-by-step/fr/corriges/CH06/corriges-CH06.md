# Chapitre 6 — Corrigés

Corrigés des exercices 6.1 et 6.2 (« Le son : sources, niveaux, monitoring et pistes »). Licence CC BY 4.0.

Les chiffres cités ont été mesurés sur l'ordinateur de l'auteur : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Exercice 6.1 — Une voix trop forte

**Réglage attendu :** curseur vers −10 dB. Mesure de l'auteur : crête à +1,1 dBFS avec le curseur à 0 dB ; à −8,8 dBFS avec le curseur à −10 dB.

```bash
python3 mesurer_niveaux.py VOTRE-FICHIER.mov --crete-max -6
```

Le script affiche « RÉUSSI » si la crête reste sous −6 dBFS.

**Pourquoi le grésillement reste audible :** le fichier `voix-trop-forte-30s.wav` est écrêté dans sa forme même ; le curseur baisse tout le son, déformation comprise. Avec un vrai micro, baissez son gain avant OBS.

---

## Exercice 6.2 — Mesurer et corriger un décalage

**Mesure attendue :** son en retard d'environ 200 ms (le fichier `clap-son-200ms.wav` est décalé de 200 ms ; OBS ajoute un écart variable au lancement des deux médias : l'auteur a mesuré de 186 à 265 ms).

**Correction :** son en retard, donc filtre « Retard vidéo (asynchrone) » sur la vidéo du clap, de la valeur mesurée.

```bash
python3 mesurer_decalage.py AVANT.mov
python3 mesurer_decalage.py APRES.mov
```

**Résultat de l'auteur, trois essais :** après correction, −2, −14 et −22 ms, sous les 33 ms d'une image.

| Constat | Cause probable | Correction |
|---|---|---|
| La mesure ne change pas après correction | Décalage de synchronisation réglé au lieu du filtre (son en retard) | Le son en retard se corrige en retardant l'image |
| Le décalage a changé de valeur | Scène changée ou médias relancés entre les deux mesures | Mesurez de nouveau, corrigez, sans changer de scène |
| Le script ne trouve pas d'éclair | Vidéo du clap masquée ou trop petite | Vidéo visible, en grand |
