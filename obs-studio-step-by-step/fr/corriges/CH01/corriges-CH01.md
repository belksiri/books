# Chapitre 1 — Corrigé

Corrigé de l'exercice 1.1 du chapitre 1 (« Ce que fait OBS Studio et comment il fonctionne »). Licence CC BY 4.0.

---

## Exercice 1.1 — À chaque besoin sa sortie

| Situation | Sortie | Chemin du son |
|---|---|---|
| (a) Tutoriel à publier la semaine prochaine | **Enregistrement** | Micro (ou voix fournie) → mélangeur audio d'OBS → encodage → fichier |
| (b) Réunion d'équipe avec le logo de l'association | **Caméra virtuelle** | La caméra virtuelle ne transporte que l'image. Votre voix passe directement du micro au logiciel de réunion, que vous réglez sur votre micro habituel |
| (c) Cours en direct dont vous gardez une copie | **Diffusion et enregistrement**, en même temps | Micro → mélangeur → encodage → plateforme de diffusion **et** fichier |
| (d) Démonstration à envoyer à un client | **Enregistrement** | Comme (a) ; un fichier se transmet par messagerie ou par un lien de partage |

**Justifications attendues :**

- **(a)** et **(d)** : rien n'est en direct. Un fichier permet de vérifier, recommencer ou couper avant d'envoyer.
- **(b)** : le logiciel de réunion attend une caméra. OBS lui en présente une, qui montre la scène composée (vous et le logo). L'erreur fréquente est de chercher le son d'OBS dans la réunion : il n'y est pas.
- **(c)** : les sorties fonctionnent en même temps. Le direct sert les participants ; le fichier, la rediffusion.

**Critère de réussite :** quatre réponses conformes, chacune justifiée ; pour (b), le son passe par le logiciel de réunion, pas par OBS.
