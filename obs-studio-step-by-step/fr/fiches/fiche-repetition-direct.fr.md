# Fiche de répétition d'un direct (chapitre 12, projet 8)

Licence CC BY 4.0. Une fiche par répétition. Répétez **en local** (MediaMTX sur `127.0.0.1`) ou en direct privé : jamais devant un public.

Date : ............ Ordinateur : ............................ Connexion : câble ☐ Wi-Fi ☐

## 1. Avant de passer au direct

| ✓ | Point | Remarque |
|---|---|---|
| ☐ | Câble réseau plutôt que Wi-Fi, si possible | |
| ☐ | Sauvegardes, synchronisations et téléchargements suspendus | |
| ☐ | Ordinateur sur secteur ; ni veille ni verrouillage de l'écran pendant le direct | |
| ☐ | Notifications coupées, fenêtres privées fermées | |
| ☐ | Scènes d'attente et de fin prêtes ; micro vérifié | |
| ☐ | Statistiques ouvertes ; clé jamais à l'écran | |

## 2. Réglages

| Réglage | Valeur choisie |
|---|---|
| Serveur (local : `rtmp://127.0.0.1:1935/livre`) | |
| Encodeur, débit vidéo (kbit/s) | |
| Débit audio (kbit/s) | |
| Débit montant mesuré × 0,75 (kbit/s) | |
| Résolution, images par seconde | |
| Intervalle des images clés | 2 s |

Ne recopiez jamais la clé de stream sur cette fiche.

## 3. Mesures pendant le direct

| Mesure | Où la lire | Notre essai | Votre valeur |
|---|---|---|---|
| Débit reçu (kbit/s) | `verifier_direct.py`, ligne « débit vidéo réel » | 4 001 | |
| Images clés (s) | `verifier_direct.py`, « intervalle images clés » | 1,97 au plus | |
| Latence (s) | horloge dans OBS et dans le lecteur, côte à côte | 1,61 | |
| Images manquées (rendu) | Statistiques | 1 | |
| Images ignorées (encodage) | Statistiques | 0 | |
| Trames perdues (réseau) | Statistiques | 0 sur 9 024 | |
| Verdict du vérificateur | `verifier_direct.py` | RÉUSSI | |

## 4. Coupure et reconnexion

| Question | Notre essai | Votre observation |
|---|---|---|
| Message de la barre d'état pendant la coupure | « Reconnexion… » | |
| Temps de reprise après la relance du serveur | 0,3 s | |
| Le spectateur reçoit-il de nouveau le flux ? | oui, vérificateur RÉUSSI | |
| Ligne du journal d'OBS qui confirme la connexion | présente | |

## 5. Bilan

| ✓ | Point |
|---|---|
| ☐ | Démarrage sur l'écran d'attente, fin sur la scène de fin |
| ☐ | Aucune trame perdue, ou cause trouvée (réseau, encodeur, rendu) |
| ☐ | Enregistrement lisible, image et son |
| ☐ | Aucune donnée personnelle ni clé à l'écran |

À corriger avant le vrai direct : ...................................................................
