# Chapitre 3 — Corrigés

Corrigés des exercices 3.1 à 3.3 et du projet du chapitre 3 (« Premier enregistrement en vingt minutes »). Licence CC BY 4.0.

Les chiffres cités ont été mesurés sur l'ordinateur de l'auteur : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. **Vos chiffres seront différents** (taille du fichier, encodeur) : c'est normal.

---

## Projet 1 — Votre première démonstration enregistrée

**Résultat de l'auteur :** fichier `.mov` de 59,9 s ; 1920 × 1080, 30 images par seconde, H.264 ; une piste audio ; 2,3 Mo.

**Vérification sans Python :** ouvrez le fichier dans QuickTime Player, puis **Fenêtre › Afficher l'inspecteur de vidéo** : durée proche de 1 min, une piste vidéo, une piste audio. Écoutez : la voix de démonstration est présente.

**Vérification avec Python :**

```bash
python3 verifier_enregistrement.py VOTRE-FICHIER.mov --duree-min 55
```

| Constat | Cause probable | Correction |
|---|---|---|
| Image noire | Autorisation d'enregistrer l'écran absente (Mac) | Chapitre 2, puis relancez OBS |
| Fichier muet | Voix non lancée, ou source coupée | Vumètre de la voix pendant l'enregistrement |
| Son en double | Capture d'écran non coupée | Haut-parleur de la capture d'écran dans le mélangeur |
| Durée bien plus courte | Arrêt trop tôt, ou pause oubliée | Surveillez la durée dans la barre d'état |

---

## Exercice 3.1 — Trente secondes contrôlées

**Critère :** la durée du fichier est de 30 s à une seconde près, **pause non comprise** : la pause n'enregistre rien. Dans l'essai de l'auteur, 6 s d'enregistrement, environ 23 s de pause et 6 s de plus ont donné un fichier de 12,0 s.

```bash
python3 verifier_enregistrement.py VOTRE-FICHIER.mov --duree-min 29
```

Si le fichier dure nettement plus de 31 s, vous avez probablement compté la pause dans les 30 secondes. Si l'inspecteur indique moins de 29 s, vous avez arrêté trop tôt.

---

## Exercice 3.2 — Le dock disparu

**Les deux chemins :**

1. Menu **Docks**, puis cliquez sur **Mélangeur audio** : la coche revient, le dock aussi.
2. Menu **Docks › Réinitialiser les Docks** : toute la disposition d'origine revient, mélangeur compris. Aucune confirmation n'est demandée.

**Verrouillage :** une fois **Verrouiller les Docks** coché, la barre de titre d'un dock ne permet plus de le déplacer ni de le détacher. La réinitialisation ne retire pas le verrouillage : décochez-le vous-même pour réorganiser votre espace.

**Critère de réussite :** vous savez nommer les deux chemins, et aucun dock ne bouge une fois verrouillé.

---

## Exercice 3.3 — Nommer les zones

| Lettre | Zone | Une chose que vous y faites |
|---|---|---|
| A | Sources | Ajouter une capture avec **+** ; masquer une source avec l'œil |
| B | Commandes | Démarrer et arrêter l'enregistrement ; ouvrir les paramètres |
| C | Aperçu | Vérifier l'image ; ajuster la taille d'une source |
| D | Transition de scènes | Choisir l'effet de passage entre deux scènes |
| E | Barre d'état | Lire la durée de l'enregistrement et la charge du processeur |
| F | Scènes | Choisir la scène active ; en ajouter une |
| G | Mélangeur audio | Lire le vumètre ; couper une source ; régler le volume |

Si une zone vous a échappé, relisez la visite guidée du chapitre 3. La disposition est celle d'une installation neuve : si vous avez déplacé des docks, la vôtre peut différer (menu **Docks › Réinitialiser les Docks**).
