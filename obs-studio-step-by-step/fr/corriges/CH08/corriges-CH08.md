# Chapitre 8 — Corrigés

Corrigés des exercices 8.1 à 8.3 et du projet du chapitre 8 (« Réglages vidéo et enregistrement de qualité »).

Les chiffres cités ont été mesurés sur l'ordinateur de l'auteur : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, avec la scène de démonstration du compagnon. **Vos chiffres seront différents** : c'est normal. Ce qui compte, c'est le raisonnement et les vérifications.

---

## Exercice 8.1 — Trois vidéos, trois réglages

Aucune réponse n'est la seule juste. Voici une solution raisonnable et ce qui la justifie.

| | (a) Tutoriel de tableur, 20 min | (b) Jeu vidéo rapide | (c) Entretien impossible à refaire |
|---|---|---|---|
| Résolution | Base = sortie = résolution de l'écran utile (souvent 1920 × 1080) | 1920 × 1080 ; 1280 × 720 si l'ordinateur peine | 1920 × 1080 |
| Images par seconde | 30 | 60 | 30 |
| Encodeur | Matériel si disponible, sinon x264 | Matériel : le processeur est déjà occupé par le jeu | Matériel, pour garder de la marge |
| Mode de débit | Qualité constante (x264 CRF 20, Apple Qualité 65) | Qualité constante, ou débit élevé si l'espace est compté | Qualité constante |
| Format | MKV ou format hybride | MKV ou format hybride | MKV ou format hybride ; voix sur des pistes séparées |

**Justifications attendues, une phrase par choix :**

- **(a)** Le texte d'un tableur doit rester net : on ne réduit pas la résolution de sortie. 30 images par seconde suffisent pour des mouvements de souris. La qualité constante économise de la place quand l'image change peu : sur notre scène, x264 CRF 20 donne 42 Mo par minute contre 61 en CBR à 8 Mbit/s.
- **(b)** Le mouvement rapide demande 60 images par seconde. Un encodeur matériel laisse le processeur au jeu : sur notre Mac, l'encodeur matériel Apple à 60 i/s consomme environ 0,6 cœur, contre 1,2 pour x264.
- **(c)** Un fichier perdu ne se rattrape pas. On choisit donc MKV, le format qui a le mieux résisté à nos arrêts brutaux (38 s récupérées sur 40, même quand le programme d'écriture s'arrête aussi), on vérifie l'espace disque avant de commencer (chapitre 8, « Prévoir l'espace disque ») et on fait un essai de 20 secondes. Avec des pistes séparées, chaque voix se corrige au montage.

**Contrôle du critère de réussite (réglage a) :**

```bash
python3 verifier_enregistrement.py VOTRE-FICHIER.mkv --resolution 1920x1080 --ips 30 --duree-min 19
```

Le vérificateur doit afficher « RÉUSSI ». Un échec sur `--ips` signale presque toujours un nombre d'images par seconde resté à 60 dans **Paramètres › Vidéo**.

**Vérification manuelle, sans Python (macOS) :** enregistrez le réglage (a) en MOV hybride ou convertissez votre MKV en MP4 (QuickTime Player n'ouvre pas le MKV). Ouvrez le fichier dans QuickTime Player, puis **Fenêtre › Afficher l'inspecteur de vidéo**. Contrôlez **Résolution** (1920 × 1080), **Format vidéo** (H.264 ou HEVC) et, après avoir déplié **Détails vidéo**, **IPS encodées** (30). Essai réalisé sur QuickTime Player 10.5, macOS 26.6.2. Sous Windows et Linux, le lecteur VLC affiche ces informations (**Outils › Informations sur le média**, d'après la documentation de VLC).

---

## Exercice 8.2 — Les encodeurs de votre ordinateur

La liste dépend de l'ordinateur et de la carte graphique. Sur le Mac de l'auteur, elle contient : AOM AV1, l'encodeur logiciel Apple VT H264, HEVC et ProRes, l'encodeur matériel Apple VT H264, HEVC et ProRes, et x264.

| Encodeur | Logiciel ou matériel | Codec |
|---|---|---|
| x264 | logiciel | H.264 |
| AOM AV1 | logiciel | AV1 |
| Encodeur logiciel Apple VT H264 / HEVC / ProRes | logiciel | H.264 / HEVC / ProRes |
| Encodeur matériel Apple VT H264 / HEVC / ProRes | matériel | H.264 / HEVC / ProRes |

Pour Windows et Linux, d'après la documentation : NVENC (NVIDIA), AMF (AMD), Quick Sync (Intel) et VA-API sont des encodeurs matériels, x264 est logiciel.

**Exemple de tableau rendu** (au même débit, CBR 8 Mbit/s, 1080p30, 20 s) :

| Encodeur | Charge du processeur | Mo par minute |
|---|---|---|
| x264 (veryfast) | 7,6 % dans **Statistiques** (0,9 cœur) | 61,1 |
| Encodeur matériel Apple VT H264 | 5,2 % dans **Statistiques** (0,6 cœur) | 59,8 |

**Choix motivé :** à taille presque égale, l'encodeur matériel charge moins le processeur. On le garde pour enregistrer pendant qu'une autre application travaille. x264 reste un bon choix sur un ordinateur puissant, ou si l'on veut exactement les mêmes réglages sur Windows, macOS et Linux.

Remarque : l'encodeur *logiciel* Apple VT H264 ne propose que le mode ABR dans **Contrôle du débit**. Si vous ne retrouvez pas CBR dans la liste, c'est normal.

---

## Exercice 8.3 — Diagnostiquer un encodage surchargé

**Pendant la panne** (x264, préréglage « veryslow », 60 i/s, CBR 8 Mbit/s) : dans notre essai, la ligne **Images ignorées (à cause d'un retard d'encodage)** a atteint 27 % (326 images sur 1 211). La fenêtre **Statistiques**, observée pendant un autre essai aux mêmes réglages, affichait 29,5 % en rouge, avec un processeur à 80 %. La ligne **Images manquées (à cause d'un retard de rendu)** restait à 0 : ce n'est donc pas le dessin de la scène qui coince, c'est l'encodeur.

**Correction :** remettez le préréglage x264 sur « veryfast » (valeur par défaut). Avec les mêmes 60 i/s et le même débit, notre essai de contrôle donne 0 image ignorée sur 1 211. D'autres corrections fonctionnent aussi : un encodeur matériel, ou 30 images par seconde.

**Si la panne ne se produit pas :** votre processeur est assez puissant pour « veryslow » à 60 i/s, ce qui est une bonne nouvelle. Pour provoquer la panne malgré tout, augmentez la charge : résolution de base et de sortie plus grande (2560 × 1440 par exemple), ou préréglage « placebo ».

**Pourquoi 27 % ici et 29,5 % dans la figure ?** Ce sont deux essais distincts aux mêmes réglages, et le compteur est cumulé depuis le début de l'enregistrement : il change d'un essai à l'autre et selon le moment de la lecture (`GetStats` juste après la capture de la figure : 365 sur 1 262, soit 28,9 %). Seuls comptent un pourcentage non nul et la ligne qui le signale.

**Critère de réussite :** le nom exact de la ligne qui a montré la panne, « Images ignorées (à cause d'un retard d'encodage) », un pourcentage non nul pendant la panne, puis 0 après la correction. Si votre ordinateur n'a ignoré aucune image même en « veryslow », l'exercice est réussi dès lors que vous avez nommé la bonne ligne et constaté qu'elle restait à 0 : un ordinateur plus puissant que le nôtre n'est pas un échec.

---

## Projet 5 — La voix et la musique sur des pistes séparées

**Résultat attendu de `verifier_pistes.py` :**

```
Pistes vidéo : 1  |  pistes audio : 3
  piste 1 (mixage  ) codec aac    niveau RMS -21.2 dBFS  → audible
  piste 2 (voix    ) codec aac    niveau RMS -27.8 dBFS  → audible
  piste 3 (musique ) codec aac    niveau RMS -22.3 dBFS  → audible
  corrélation pistes 2 et 3 : 0.0
RÉUSSI : trois pistes audibles et distinctes.
```

(Sortie réelle de l'essai de l'auteur ; la première ligne, qui donne le nom du fichier, est omise.)

Dans notre essai, à partir d'une configuration neuve et du profil « CH08 Pistes séparées (x264) », les niveaux étaient : piste 1 (mélange) −21,2 dBFS, piste 2 (voix) −27,8 dBFS, piste 3 (musique) −22,3 dBFS. La corrélation entre les pistes 2 et 3 était de 0,0, ce qui montre qu'elles sont bien différentes.

**Si le vérificateur refuse le fichier :**

Le vérificateur affiche « À REVOIR : » suivi de la raison :

| Début du message | Cause probable | Correction |
|---|---|---|
| « 1 piste(s) audio au lieu de 3 » | Pistes 2 et 3 non cochées dans l'onglet **Enregistrement**, ou mode de sortie Simple | Mode Avancé ; cochez les pistes 1, 2 et 3 |
| « piste 2 silencieuse » (ou 3) | La source n'est pas affectée à cette piste | **Propriétés audio avancées**, colonne **Pistes** |
| « les pistes 2 et 3 semblent identiques » | La voix et la musique sont affectées aux mêmes pistes | Voix sur 1 et 2 ; musique sur 1 et 3 |
| « la piste 1 est plus faible qu'une piste isolée » | Une source manque dans le mélange | Cochez la piste 1 pour les deux sources |

**Vérification manuelle, sans Python :** ouvrez le MKV dans VLC (gratuit, macOS, Windows et Linux). Le menu **Audio** doit proposer trois pistes (« Audio Track » › Track 1, 2 et 3 dans notre essai, VLC 3.0.20 en anglais sur macOS). Choisissez chaque piste en lecture : la 1 contient voix et musique, la 2 la voix seule, la 3 la musique seule. QuickTime Player ne convient pas ici : il n'ouvre pas le MKV et son inspecteur ne détaille qu'une piste audio.

**Variante avec votre micro :** le résultat attendu est le même. Si la piste 2 est jugée muette, parlez pendant l'enregistrement et vérifiez le vumètre du micro dans le mélangeur. Les enregistrements contenant votre voix restent chez vous : ne les publiez pas sans le vouloir.
