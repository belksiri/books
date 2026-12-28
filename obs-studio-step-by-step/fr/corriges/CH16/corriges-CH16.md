# Chapitre 16 — Corrigé du projet 10

Corrigé du projet 10 (« Projet final : produire une émission complète »). Licence CC BY 4.0. Mesures : MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3 ; serveur local MediaMTX 1.23.0 sur 127.0.0.1, jamais exposé à Internet.

---

## Projet 10 — Produire une émission complète

**Corrigé :** la collection `collections/GROUPE-E/<langue>/PRJ-10.json` (« Pas à pas — Émission »). Elle contient six scènes d'émission, qui réutilisent par référence les scènes du studio du projet 6, ainsi que les transitions Fondu et Stinger. Le conducteur est `automatisation/conducteur-emission.<langue>.json`.

**Pistes :**

| Source | Pistes | Sourdine |
|---|---|---|
| Présentateur (fond vert) | 1 et 2 | non |
| Invité (vidéo) | 1 et 3 | non |
| Musique | 1 et 4 | non |

Dans notre premier essai, les pistes réglées par WebSocket n'avaient pas été gardées dans le fichier de la collection, qu'OBS n'avait pas réenregistré : c'est la cause de son échec (ci-dessous). Avant de dérouler l'émission, revérifiez les pistes dans les propriétés audio avancées.

**Essai de l'auteur (T-PRJ10, second passage, RÉUSSI)** : déroulé par `prj10_conducteur.py --diffuser` ; enregistrement Apple H.264 matériel à 8 000 kbit/s, direct vers le serveur local à 4 000 kbit/s.

```
OK   A1 vidéo lisible              h264 1920x1080  (+1 pt)
OK   A2 définition 1920x1080       1920x1080  (+1 pt)
OK   A3 images par seconde ≈ 30    30.00
OK   A4 durée de 8 à 10 min        8.33 min  (+1 pt)
OK   B1 quatre pistes audio        4 piste(s)  (+1 pt)
OK   B2 chaque piste audible       1: -15 dB ; 2: -17 dB ; 3: -16 dB ; 4: -31 dB  (+1 pt)
OK   B3 pistes 2, 3, 4 distinctes  2-3: 0.11 ; 2-4: -0.98 ; 3-4: -0.12  (+1 pt)
OK   C1 déroulé dans l'ordre       Générique → Présentation → Démonstration → Invité → Conclusion → Fin de l'émission  (+1 pt)
OK   C2 images perdues < 0,5 %     0.00 %  (+1 pt)
Points automatiques : 8 sur 8
RÉUSSI
```

Le conducteur a respecté les heures prévues à 0,1 s près : dernière scène à 480,1 s au lieu de 480 s, fin à 500,1 s. Aucune des 15 008 images n'a été perdue. Le direct, suivi pendant 420 s par `verifier_direct.py`, a donné 29,99 images par seconde, 4 000 kbit/s et une image clé toutes les 2 s au plus, avec un son AAC à −20,1 dB : RÉUSSI.

**Premier essai, ÉCHEC (journal d'essai de l'auteur, non fourni)** : B3 « NON ». Les pistes 2, 3 et 4 étaient identiques (corrélations de 1,00) et la présentatrice était en sourdine. Les pistes avaient été réglées par WebSocket, mais la collection n'avait pas été enregistrée. Le chapitre cite cet essai dans l'encadré « Vous devez voir » de la section 16.5.

**Les 12 points manuels** se notent à l'écoute et au visionnage, grille du chapitre en main (titres lisibles, incrustation sans liseré, bandeau de l'invité sans masquer le visage, voix intelligibles, musique sous les voix, fin sans coupure…). Ils n'ont pas été notés pour ce corrigé : aucune écoute au casque n'a été faite pour le livre, et ces points dépendent du jugement de celui qui écoute.

Total visé avant de passer au direct public : 16 sur 20 au moins, dont les 8 points automatiques.

| Constat | Cause probable | Correction |
|---|---|---|
| B3 « NON », corrélations 1,00 | Sources restées sur toutes les pistes | Tableau des pistes, puis enregistrer la collection |
| Piste 2 silencieuse | Présentatrice en sourdine | Retirez la sourdine dans le mélangeur |
| C1 : une scène manque | Scène renommée après l'écriture du conducteur | Corrigez le conducteur ou la collection |
| A4 : 7 min 59 s | Enregistrement démarré après le générique | Démarrez l'enregistrement avant la première scène |
