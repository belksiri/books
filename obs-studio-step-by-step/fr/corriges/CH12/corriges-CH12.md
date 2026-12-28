# Chapitre 12 — Corrigés

Corrigés de l'exercice 12.1 et du projet 8 (« Diffuser en direct sans risque »). Licence CC BY 4.0. Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3, serveur MediaMTX 1.23.0 sur `127.0.0.1` (boucle locale, aucun réseau extérieur). Aucun direct public n'a été fait ; la clé utilisée, `livre-obs-test`, est fictive.

---

## Exercice 12.1 — Trois débits, un verdict

**Réglages :** sortie simple, encodeur matériel (Apple VT H264), son 160 kbit/s, 1920 × 1080 à 30 i/s ; serveur `rtmp://127.0.0.1:1935/livre`. Pour chaque débit, une minute de direct, puis :

```
python3 verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --debit MIN MAX
```

avec MIN et MAX à ± 15 % du débit demandé.

| Débit demandé | Bornes (± 15 %) | Débit reçu | Images clés | Trames perdues | Verdict |
|---|---|---|---|---|---|
| 2 500 kbit/s | 2 125 – 2 875 | 2 503 kbit/s | 1,97 s au plus | 0 / 1 876 | RÉUSSI |
| 4 000 kbit/s | 3 400 – 4 600 | 3 982 kbit/s | 1,97 s au plus | 0 / 1 874 | RÉUSSI |
| 6 000 kbit/s | 5 100 – 6 900 | 6 000 kbit/s | 1,96 s au plus | 0 / 1 876 | RÉUSSI |

En boucle locale, le « réseau » ne limite rien : les trois débits passent. Sur une vraie connexion, c'est le débit montant qui décide.

**Le calcul pour 5 000 kbit/s montants :**

- 75 % de 5 000 = **3 750 kbit/s** au total, son compris ;
- son : 160 kbit/s → vidéo : 3 750 − 160 = 3 590 kbit/s ;
- choix arrondi : **3 500 kbit/s de vidéo** + 160 de son = 3 660 kbit/s. C'est sous la limite.

Avec 3 500 kbit/s, réglez la sortie en **720p à 30 i/s** : c'est au-dessus du minimum de YouTube pour cette définition (3 000) et du débit conseillé par Twitch (3 000). Le 1080p demande au moins 4 500 à 5 000 kbit/s (tableau des débits du chapitre, ⚑ à revérifier sur la plateforme).

| Constat | Cause probable | Correction |
|---|---|---|
| « débit vidéo réel » NON, très bas | Scène presque fixe : l'encodeur économise | Normal pour un écran fixe ; mesurez sur une scène animée |
| « intervalle images clés » NON (8 s) | Serveur personnalisé + x264 en sortie simple | Encodeur matériel, ou mode avancé avec un intervalle de 2 s |
| « connexion » NON | MediaMTX non lancé, ou clé différente | Lancez le serveur ; même clé dans OBS et dans l'adresse |

---

## Projet 8 — Répétition générale d'un direct en local

**Corrigé :** la collection `collections/GROUPE-D/<langue>/PRJ-08.json` (« Écran d'attente », « Direct — répétition », « Fin du direct »). Dans « Horloge », choisissez la fenêtre de `horloge.py`.

**Fiche de répétition remplie par l'auteur** (troisième passage) :

| Mesure | Valeur |
|---|---|
| Durée du direct | 300,8 s |
| Trames envoyées, perdues | 9 024, **0** |
| Images manquées (rendu), ignorées (encodage) | 1, 0 |
| Débit moyen (statistiques d'OBS) | 4 173 kbit/s |
| Vérificateur, 280 s | RÉUSSI : h264 1920 × 1080, 29,99 i/s, 4 001 kbit/s, images clés 1,97 s au plus, aucun trou, son AAC 160 kbit/s |
| Latence (médiane de 7 lectures) | 1,61 s (de 1,58 à 1,64 s) |
| Coupure : serveur relancé après | 10,1 s |
| Reprise du direct | 0,3 s après la relance ; vérificateur RÉUSSI sur 15 s |
| Fichier enregistré | 335 s, image et son |

**Extrait du journal d'OBS pendant la coupure** (abrégé) :

```
Disconnected from rtmp://…/livre
Output 'simple_stream': Reconnecting in 2.00 seconds..
Connection to rtmp://…/livre failed: -2
Output 'simple_stream': Reconnecting in 3.01 seconds..
Output 'simple_stream': Reconnecting in 4.54 seconds..
Connection to rtmp://…/livre failed: -2
Connection to rtmp://…/livre (127.0.0.1) successful
```

Le code −2 veut dire « connexion impossible » : le serveur était arrêté. C'est attendu pendant la coupure.

| Constat | Cause probable | Correction |
|---|---|---|
| Le vérificateur refuse la fin | Coupure pendant la scène de fin, sans son | Coupez pendant « Direct — répétition » |
| « Reconnexion » sans fin | Serveur non relancé, ou adresse changée | Relancez MediaMTX avec le même fichier de réglages |
| Latence illisible | Horloge masquée ou trop petite dans le lecteur | Agrandissez la fenêtre du lecteur ; horloge en grand |
| Horloge noire dans OBS | Fenêtre non choisie, ou écran verrouillé | Propriétés de « Horloge » ; ne verrouillez pas l'écran |
