# Chapitre 5 — Corrigés

Corrigés des exercices 5.1 et 5.2 (« Capturer écran, fenêtres, applications et médias »). Licence CC BY 4.0.

---

## Exercice 5.1 — La notification invisible

**Ce que vous devez constater :** la bannière s'affiche sur votre écran, par-dessus la fenêtre de démonstration ; dans la vidéo, la fenêtre reste intacte. Avec la méthode « Capture d'écran », la bannière apparaît dans la vidéo : supprimez ce second fichier.

**Pourquoi :** la capture de fenêtre ne reçoit que l'image de la fenêtre choisie, même quand une autre passe devant.

**Note de l'auteur :** l'essai fait pour le livre a montré une capture de fenêtre inchangée pendant la notification, mais n'a pas pu vérifier, sans photographier l'écran, que la bannière était bien visible. C'est votre essai qui le confirme.

| Constat | Cause probable | Correction |
|---|---|---|
| Aucune notification ne s'affiche | Mode de concentration actif, ou notifications du Terminal refusées | Réglages Système › Notifications ; ou un rappel de test |
| La notification est dans la vidéo | Méthode « Capture d'écran » | Méthode « Capture de Fenêtre » |

---

## Exercice 5.2 — Un titre qui change tout seul

**Réglages :** source Texte (FreeType 2), Mode de saisie du texte : Depuis un fichier ; Fichier texte : votre copie de `titre.fr.txt`.

**Ce que vous devez constater :** quelques secondes après l'enregistrement du fichier, le titre change dans l'aperçu. Essai de l'auteur : moins de 3 secondes.

| Constat | Cause probable | Correction |
|---|---|---|
| Le titre ne change pas | Vous modifiez un autre fichier que celui choisi | Vérifiez le chemin dans les propriétés |
| Caractères accentués illisibles | Fichier enregistré dans un autre codage | Enregistrez-le en UTF-8 |
