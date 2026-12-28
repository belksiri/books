# Chapitre 7 — Corrigés

Corrigé de l'exercice 7.1 (« Une voix claire : les filtres audio »). Licence CC BY 4.0.

Les chiffres cités ont été mesurés sur l'ordinateur de l'auteur : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, avec la voix bruitée du compagnon (une voix synthétique, sans mots).

---

## Exercice 7.1 — Nettoyer une voix enregistrée

**Chaîne attendue, de haut en bas :**

| Filtre | Réglages |
|---|---|
| Suppression du bruit | Méthode RNNoise |
| Noise Gate | Seuil de fermeture −40 dB ; seuil d'ouverture −30 dB ; temps par défaut |
| Égaliseur 3 bandes | Basses −6 dB |
| Compresseur | Ratio 4:1 ; seuil −20 dB ; gain en sortie 4 dB |
| Limiteur | Seuil −3 dB |

**Mesures de l'auteur** (`mesurer_niveaux.py`) :

| Fichier | Bruit de fond | Voix | Écart | Crête |
|---|---|---|---|---|
| Sans filtre | −39,2 dBFS | −9,1 dBFS | 30,1 dB | −0,9 dBFS |
| Avec la chaîne | −78,0 dBFS | −14,3 dBFS | 63,7 dB | −5,8 dBFS |

La sonie baisse (de −12,6 à −16,4 LUFS) : la chaîne retire le bruit et resserre la voix. Montez le gain en sortie du compresseur pour retrouver le volume, le limiteur protège des crêtes.

| Constat | Cause probable | Correction |
|---|---|---|
| Écart peu amélioré | Ordre inversé (compresseur avant la suppression) | Rangez : nettoyer, façonner, protéger |
| Débuts de mots coupés | Seuils de la porte trop hauts | Baissez le seuil d'ouverture |
| Crête au-dessus de −3 dBFS | Limiteur absent ou pas en dernier | Limiteur en bas de la liste |
