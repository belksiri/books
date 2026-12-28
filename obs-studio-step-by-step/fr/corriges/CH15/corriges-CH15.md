# Chapitre 15 — Corrigés

Corrigés des exercices 15.1 et 15.2 (« Performances, dépannage et sauvegarde »). Licence CC BY 4.0. Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Niveaux de son lus par obs-websocket (`InputVolumeMeters`), pas au casque.

---

## Exercice 15.1 — Réparer une collection défectueuse

**Corrigé :** la collection `collections/fr/ch15-exercice-15-1-corrige.json` (remplacez `fr` par votre langue). La collection à réparer, `collections/fr/ch15-exercice-15-1-a-reparer.json`, en dérive par cinq défauts volontaires, un par symptôme du chapitre.

| # | Symptôme | Cause | Diagnostic | Réparation | Vérification |
|---|---|---|---|---|---|
| 1 | Fenêtre « Fichiers manquants » ; fond noir dans « Cours » | Nom de fichier erroné : `fond_cours.png` au lieu de `fond-cours.png` | `verifier_collection.py` : « fichier introuvable sur ce poste » | Désignez `fond-cours.png` (dossier `medias/CH09`) | La collection se rouvre sans la fenêtre ; le fond est visible |
| 2 | Zone de capture vide | « Capture de la démonstration » : aucune fenêtre choisie (`window = 0`) : une capture de fenêtre est toujours à rechoisir sur un autre ordinateur | Propriétés de la capture ; `verifier_collection.py` signale l'identifiant de fenêtre | Choisissez la fenêtre voulue | La fenêtre apparaît et suit ses changements |
| 3 | Pas de voix | Source « Voix du cours » en sourdine | Le vumètre ne bouge pas ; l'icône de sourdine est active | Retirez la sourdine | Le vumètre bouge |
| 4 | Voix saturée, une fois la sourdine retirée | Filtre « Gain » à +24 dB sur la voix | La crête atteint le haut du vumètre | Supprimez le filtre, ou ramenez-le à 0 dB | Crêtes sous −3 dB |
| 5 | Voix en retard sur l'image | Décalage de synchronisation de 400 ms sur la voix | Propriétés audio avancées : colonne « Décalage de synchronisation » | Remettez 0 ms | Image et son coïncident (méthode du chapitre 6) |

**Essai de l'auteur (RÉUSSI, collection en français)**

| Mesure | Avant réparation | Après réparation |
|---|---|---|
| Fenêtre « Fichiers manquants » à l'ouverture | oui | — |
| `verifier_collection.py` | code 1 : « Fond du cours » introuvable ; « Capture de la démonstration » avec `window = 0` | — |
| Luminance moyenne du rendu de « Cours » (0 à 255) | 2,3 | 238,8 |
| Voix en sourdine | oui | non |
| Crête de la voix | +18 dBFS (sourdine retirée, gain présent) | −6 dBFS |
| Décalage de synchronisation de la voix | 400 ms | 0 ms |
| Écart moyen avec le rendu du corrigé (0 = identique) | — | 3,79 |

L'écart résiduel vient de la fenêtre capturée, qui n'est pas la même que dans le corrigé.

Un premier passage de l'essai, avec les quatre premiers défauts seulement, a donné des valeurs voisines : luminance 2,3 puis 238,9 ; crête −6 dBFS après réparation ; écart 3,96. Le cinquième défaut a été ajouté ensuite pour que l'exercice évalue aussi la synchronisation.

---

## Exercice 15.2 — Sauvegarder et restaurer

**Essai de l'auteur (RÉUSSI)** : les fichiers de la collection « Pas à pas — Émission » et du profil du livre ont été copiés dans un dossier d'essai, ce qui revient à les exporter. La copie de la collection a ensuite été rechargée sous un autre nom. Les menus « Exporter » et « Importer » n'ont pas été pilotés : leurs boîtes de dialogue sont celles du système.

| Contrôle | Résultat |
|---|---|
| Scènes | les mêmes 10 scènes, dans le même ordre |
| Sources | les mêmes 17 sources |
| Fichiers du profil exporté | `basic.ini`, `recordEncoder.json` |
| Champs sensibles dans le profil exporté | 0 (aucun service de diffusion configuré dans ce profil) |
| `verifier_collection.py` | code 0 ; chemins absolus signalés, sous `/Users/Shared`, tous présents |

**Ce que l'export ne contient pas :** les médias eux-mêmes (seuls leurs chemins), les extensions, les scripts intégrés et le mot de passe du serveur WebSocket. Un profil qui contient une clé de diffusion (`service.json`) ne se partage jamais.

| Constat | Cause probable | Correction |
|---|---|---|
| Fenêtre « Fichiers manquants » après import sur un autre ordinateur | Médias à un autre emplacement | « Rechercher dans le dossier… », ou `verifier_collection.py --corriger` |
| Réglages de sortie perdus | Profil non exporté | Exportez aussi le profil |
| Sources disposées autrement | Collection créée pour une autre définition | Collection de scènes › Définir la résolution de base (section 15.7) |
