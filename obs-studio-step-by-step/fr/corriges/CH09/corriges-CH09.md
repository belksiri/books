# Chapitre 9 — Corrigés

Corrigés de l'exercice 9.1 et du projet 4 (« Compositions : filtres vidéo, masques et incrustations »). Licence CC BY 4.0.

Les chiffres cités ont été mesurés sur l'ordinateur de l'auteur : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, avec les médias du compagnon (dessins de synthèse, aucune vraie caméra).

---

## Exercice 9.1 — Retrouver les couleurs

**Réglages attendus** (filtre « Correction des couleurs » sur la vidéo terne) :

| Réglage | Valeur | Pourquoi |
|---|---|---|
| Contraste | 0,60 | La vidéo terne a un contraste réduit à 80 % |
| Saturation | 0,50 | Sa saturation est réduite à 55 % |
| Luminosité | 0,02 | Elle a été assombrie de 0,05 ; le contraste rattrape le reste |
| Multiplication de couleur | `#fff4ff` | Baisse légèrement le vert pour compenser la dominante bleu-vert |
| Gamma, teinte, opacité | par défaut | — |

**Mesures de l'auteur** (`comparer_images.py`, tolérance 6 % par quart d'image) :

| Image | Quart le plus différent | Verdict |
|---|---|---|
| Vidéo terne, sans filtre | 94,9 % | À REVOIR |
| Avec les réglages ci-dessus | 5,8 % | CONFORME |

Le résultat est juste sous la tolérance : de petits écarts de réglage suffisent à passer au-dessus. Ajustez par petits pas (0,05) en regardant la joue et la chemise. Ces réglages sont les meilleurs de 81 combinaisons essayées (écart moyen RVB 53 → 13,8 sur trois zones).

| Constat | Cause probable | Correction |
|---|---|---|
| Image verdâtre | Multiplication trop forte | Revenez à `#ffffff`, puis baissez un seul canal |
| Toujours terne | Saturation ou contraste à 0 | Montez-les |
| « À REVOIR » dans un seul quart | Une zone mal corrigée (fond ou chemise) | Comparez l'image d'écarts (`--ecarts ecarts.png`) |

---

## Projet 4 — Habiller une vidéo pédagogique

**Corrigé :** la collection `collections/GROUPE-C/<langue>/PRJ-04.json`, à préparer avec `generer_collections.py` (voir LISEZMOI). Elle contient :

| Scène | Éléments, de bas en haut | Filtres |
|---|---|---|
| Bandeau de nom | Fond du bandeau, Nom (« Léa »), Fonction (« Formatrice ») | — |
| Habillage du cours | Titre du cours, Bandeau de nom (scène, transition à l'affichage : Fondu 300 ms) | — |
| Cours — webcam ronde | Fond du cours, Webcam (rognée 280 px à gauche et à droite, × 0,667), Cadre rond, Habillage du cours | Webcam : Correction des couleurs ; Appliquer un LUT (lut-chaude.cube, 0,5) ; Masque d'image/mélange (masque-rond.png, canal alpha) |
| Cours — fond vert | Fond du cours (référence), Intervenant (fond vert) rogné 300 px de chaque côté, Habillage du cours | Intervenant : Incrustation par chrominance (vert, réglages par défaut) ; Appliquer un LUT (0,5) |

**Mesures de l'auteur :** capture de la sortie comparée à `image-cible-prj04.fr.png` : 0 % dans chaque quart, CONFORME. Témoin sans correction des couleurs : 20,1 % dans un quart, À REVOIR. Collection rechargée dans OBS : rendu 0,6 %, CONFORME.

**Limite :** sans le masque, le vérificateur répond encore CONFORME, car les coins de la vidéo sont gris clair sur un fond gris clair. Vérifiez la forme ronde à l'œil.
