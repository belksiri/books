# Chapitre 4 — Corrigés

Corrigés des exercices 4.1 et 4.2 et du projet 2 (« Scènes et sources : organiser une mise en page »). Licence CC BY 4.0.

Les chiffres cités ont été relevés sur l'ordinateur de l'auteur : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Projet 2 — Une présentation en quatre scènes

**État attendu :** cinq scènes, dans cet ordre : Accueil, Écran, Écran avec intervenant, Fin, Habillage.

| Scène | Éléments, du premier plan au fond |
|---|---|
| Habillage | Logo (réduit au tiers, en haut à droite) |
| Accueil | Titre « Atelier du jeudi » ; Logo (référence, à gauche) ; Fond accueil (verrouillé conseillé) |
| Écran | Habillage (scène imbriquée, verrouillée) ; Capture de la démo (plein canevas) ; Couleur de fond |
| Écran avec intervenant | Habillage (verrouillée) ; Bandeau (groupe : Nom, Intervenant) ; Capture de la démo (référence, réduite) ; Couleur de fond (référence) |
| Fin | Logo (référence, centré) ; Merci ; Fond fin |

Intervenant : position X 1420, Y 252 ; rognage 340 px à gauche et à droite ; son coupé.

**Vérification :** cliquez sur chaque scène et comparez à la figure 4.11 du livre. Déplacez le logo dans Habillage : il doit bouger dans Écran et dans Écran avec intervenant, pas dans Accueil ni dans Fin (ce sont des références de la même source, mais d'autres éléments).

**La collection fournie** (`collections/fr/ch04-projet-02-construire.json`) contient des chemins à compléter. Préparez-la depuis le dossier du compagnon :

```bash
python3 scripts/generer_collections.py GROUPE-B PRJ-02 --langues fr --medias "$PWD/medias" --sortie a-importer
```

Puis menu Collection de scènes › Importer, choisissez le fichier produit, `a-importer/PRJ-02.json`, et ouvrez les propriétés de « Capture de la démo » et choisissez la fenêtre de démonstration. Sans cette étape, les deux scènes d'écran montrent une image vide.

| Constat | Cause probable | Correction |
|---|---|---|
| Le logo ne bouge que dans une scène | Logo ajouté deux fois, au lieu d'Habillage | Remplacez-le par la scène Habillage |
| Médias manquants à l'import | Dossier des médias déplacé | Rechoisissez chaque fichier, ou réinstallez les ressources |
| Écran vide | Fenêtre de démonstration non choisie ou fermée | Ouvrez-la, puis rechoisissez-la |

---

## Exercice 4.1 — Reproduire une image cible

**Valeurs exactes** (fichier `medias/CH04/image-cible.fr.json`, canevas 1920 × 1080) :

| Élément | Position (X, Y) | Échelle | Rognage |
|---|---|---|---|
| Fond fin | 0, 0 | 1 | — |
| Diapositive (`diapo-2.png`) | 60, 60 | 0,6 | — |
| Intervenant | 1290, 60 | 0,95 | 340 px à gauche et à droite |
| Logo | 60, 800 | 0,4 | — |
| Texte « Votre nom » | 1290, 780 | 1 | — |

**Vérification :** ouvrez `image-cible.fr.png` à côté de votre aperçu ; chaque bord doit tomber sur le même trait de la grille, à moins de 20 px près. La fenêtre de transformation montre les valeurs de votre élément : comparez-les au tableau.

---

## Exercice 4.2 — De la copie à la référence

**Ce que vous devez constater :** après la modification de la source d'origine, l'élément collé par référence montre le nouveau texte ; la copie en double (« Merci 2 ») garde l'ancien : c'est une autre source.

**État final attendu :** supprimez « Merci 2 » (corbeille du dock Sources), puis collez de nouveau par référence : une seule source « Merci », visible dans Fin et dans Accueil. Dans le menu Ajouter une Source › Texte, la liste des sources existantes ne doit plus montrer « Merci 2 ».
