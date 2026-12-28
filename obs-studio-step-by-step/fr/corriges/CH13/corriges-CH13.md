# Chapitre 13 — Corrigés

Corrigés des exercices 13.1 et 13.2 et des projets 6 et 7 (« Caméra virtuelle et studio de présentation »). Licence CC BY 4.0. Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3. Aucune caméra réelle, aucun micro ni aucune application de visioconférence n'ont été ouverts : le « client » de la caméra virtuelle était OBS lui-même.

Écarts : différence moyenne entre deux images, de 0 (identiques) à 255 (noir contre blanc), mesurée sur des rendus 1280 × 720.

---

## Projet 6 — Un studio virtuel sans fond vert physique

**Corrigé :** la collection `collections/GROUPE-D/<langue>/PRJ-06.json`. Elle contient « Plateau », « Habillage du studio », les plans large, serré et diapositive, et « Retour caméra virtuelle ». Dans « Retour », choisissez le périphérique « OBS Virtual Camera » : il est laissé vide dans le corrigé.

**Le calcul du plan serré.** Le présentateur occupe la droite du plateau. On garde x de 1030 à 1920 et y de 180 à 680 :

- rognage : 1030 à gauche, 1920 − 1920 = **0** à droite, **180** en haut, 1080 − 680 = **400** en bas ;
- zone gardée : 890 × 500 ; 890 ÷ 500 = 1,78, le format 16:9 : aucune bande noire ;
- agrandissement : 1920 ÷ 890 = **2,16**, sous la limite de 2,5.

**Contrôle de l'auteur :** collection rechargée dans OBS, dans les cinq langues du compagnon. Aucun média manquant. Présentateur en lecture. Écart avec les rendus du chapitre : 0,6 à 1,2 pour le plan large, 0,3 à 0,9 pour le plan serré. Les textes du bandeau changent selon la langue.

| Constat | Cause probable | Correction |
|---|---|---|
| Présentateur devant le bureau | Ordre des sources | « Bureau » au-dessus du présentateur dans la liste |
| Bandes noires dans le plan serré | Zone rognée hors du 16:9 | Recalculez : largeur ÷ hauteur = 1,78 |
| Liseré vert autour du présentateur | Chrominance trop faible | Augmentez la similarité par petits pas (chapitre 9) |
| Présentateur absent d'un plan envoyé | Type « Scène » et vidéo réglée par défaut | Décochez « Reprendre depuis le début quand cette source redevient active », relancez OBS |

---

## Projet 7 — Animer un webinaire avec la caméra virtuelle

**Mesures de l'auteur** (étape 4, retour dans OBS) :

| Mesure | Valeur |
|---|---|
| Image reçue comparée à la scène envoyée | écart 0,32 |
| La même, comparée à l'image en miroir | écart 72,4 : l'image reçue est à l'endroit |
| Image reçue comparée à du noir | écart 95,1 : l'image n'est pas vide |
| Suivi d'un changement dans la scène | 0,1 s |
| Entrée audio « OBS » créée dans le système | non |
| Processeur d'OBS, sans caméra virtuelle / avec / avec un client | 4,39 % / 4,18 % / 4,11 % |

L'étape 3 (Photo Booth, FaceTime, Caméra, Cheese) **n'a pas été faite** : elle aurait allumé la caméra du Mac. Le miroir d'aperçu propre à chaque application n'a donc pas été observé.

| Constat | Cause probable | Correction |
|---|---|---|
| « OBS Virtual Camera » absente de l'application | Extension non autorisée (macOS), ou application ouverte avant le démarrage | Réglages du système ; relancez l'application |
| Image figée, contours dédoublés | Type « Programme » et retour au programme | Type « Scène », ou retour dans un projecteur |
| Texte inversé chez vous seulement | Miroir de l'aperçu de l'application | Normal : les autres participants le lisent à l'endroit |
| Aucun son chez les participants | La caméra virtuelle ne transmet que l'image | Choisissez le micro dans l'application |

---

## Exercice 13.1 — Changer de plan pendant la séance

**Réglages :** type « Programme » ; « Retour caméra virtuelle » dans un projecteur : clic droit sur la source › « Ouvrir le projecteur de Source » › « Fenêtré » ; transition Fondu de 300 ms.

| Mesure | Valeur |
|---|---|
| Projecteur comparé au programme | écart 0,46 |
| Suivi d'un changement de plan, transition comprise | 0,42 à 0,53 s (4 changements) |
| Écart après le changement | 0,48 à 1,39 |
| Le présentateur bouge-t-il dans le retour ? | oui, l'image change en moins d'1 s |

**Le piège, vérifié :** le même retour placé **au programme**, avec le type « Programme », donne une image figée, aux contours dédoublés et colorés. L'image envoyée se renvoie à elle-même. Le projecteur évite la boucle, car il n'entre pas dans le programme.

---

## Exercice 13.2 — Un troisième plan, sans nouvelle source

**Le calcul.** Le cadre de la diapositive mesure 872 × 490, placé en 134, 164, sur un canevas de 1920 × 1080 :

- à gauche : **134** ;
- à droite : 1920 − (134 + 872) = **914** ;
- en haut : **164** ;
- en bas : 1080 − (164 + 490) = **426** ;
- zone gardée : 872 × 490 ; 872 ÷ 490 = 1,78, le format 16:9 ;
- agrandissement : 1920 ÷ 872 = **2,2**.

Dans « Studio — diapositive » : la scène « Plateau » seule, sans « Habillage du studio » ; transformation : « Ajuster », 1920 × 1080, puis le rognage ci-dessus.

**Contrôle de l'auteur :** rendu comparé à la diapositive seule, écart 0,67 ; comparé au plan large, 132,9. Le plan ne montre ni le présentateur ni le décor.

**Changer de diapositive** (diapo-1 → diapo-2, dans « Plateau ») :

| Plan | Change-t-il ? | Mesure |
|---|---|---|
| Studio — plan large | oui, dans l'écran du décor | 1,47 % des pixels de l'écran changés |
| Studio — diapositive | oui | 1,45 % des pixels changés |
| Studio — plan serré | **non** | 0 % hors du présentateur : le plan commence en x = 1030, l'écran s'arrête en x = 1006 |

Les deux diapositives ont le même fond : seuls le chiffre, la couleur et les repères changent, d'où ces petits pourcentages.
