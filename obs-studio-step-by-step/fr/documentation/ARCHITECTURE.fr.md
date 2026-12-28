# Organisation du compagnon

Ce document explique où se trouve chaque ressource et pourquoi. Pour démarrer, lisez plutôt `demarrage/GUIDE-DEBUTANT.fr.md`.

## Principes

1. **Une ressource, un seul endroit.** Les médias sont rangés par chapitre dans `medias/CHnn/`, une seule fois, même quand plusieurs projets les utilisent. Les collections pointent vers eux.
2. **Commun et localisé séparés.** Les médias, les scripts et les réglages sont communs aux cinq langues. Ce qui se lit dans OBS (noms des scènes, des sources, des profils, textes affichés) existe dans chaque langue : `collections/<langue>/`, `profils/<langue>/`. Les guides sont pour l'instant en français (suffixe `.fr.md`).
3. **Rien de personnel.** Aucun fichier ne contient de chemin propre à un ordinateur, de mot de passe ou de vraie clé de diffusion. Les chemins des médias sont résolus sur votre ordinateur, par `installer_ressources.py` ou par OBS lui-même.
4. **Les commandes et les identifiants ne se traduisent pas.** Noms de fichiers, options des scripts, clés des réglages et identifiants de types de source sont les mêmes dans toutes les langues.

## Arborescence

```text
obs-studio-pas-a-pas-compagnon/
├── README.md, LISEZMOI.md        point d'entrée (plusieurs langues), mode d'emploi (français)
├── LICENCES.md, LICENSES/        licences de chaque dossier et leurs textes complets
├── SHA256SUMS.txt                empreinte de chaque fichier
├── demarrage/                    guide du débutant
├── collections/<langue>/         12 collections de scènes (fr, en, de, es, nl)
├── profils/<langue>/             9 profils (dossiers à importer tels quels)
├── medias/CHnn/                  médias par chapitre, avec leur manifeste
├── exercices/                    tableau des exercices : ressources, critère, corrigé, validation
├── corriges/CHnn/                corrigés par chapitre
├── projets/                      une fiche par projet
├── scripts/                      préparation, vérificateurs, mesure, fenêtres de démonstration
├── automatisation/               WebSocket : client, exemples, projet 9 et ses tests, conducteur
├── scripts-obs/                  script intégré à OBS (Lua et Python)
├── serveur/                      configuration et mode d'emploi du serveur local
├── fiches/                       fiches à imprimer et mémento
├── mises-a-jour/                 changements d'OBS après la 33.0.3, errata
├── documentation/                ce document, compatibilité, profils, médias, manifeste
└── modeles/, chaines/            sources de régénération des collections et des profils
```

## Les noms de fichiers

| Ressource | Convention | Exemple |
|---|---|---|
| Collection | `chNN-<projet ou exercice>-<sujet>.json`, rangée par langue | `collections/fr/ch09-projet-04-composer.json` |
| Collection d'un projet autonome | même nom, langue en suffixe | `ch09-projet-04-composer.fr.json` |
| Nom de la collection dans OBS | préfixe de la langue, tiret cadratin, sujet | « Pas à pas — Composer », « Step by Step — Compose » |
| Profil | `PAP_<usage>_<définition et cadence>_<encodeur>` | `PAP_Tutoriel_1080p30_x264` |
| Nom du profil dans OBS | préfixe de la langue, usage, encodeur | « Pas à pas — Tutoriel 1080p30 (x264) » |
| Média | sujet, durée ou définition, langue s'il contient du texte | `demo-ch08-1080p60-20s.mp4`, `image-cible-prj04.fr.png` |
| Guide | sujet, langue | `GUIDE-DEBUTANT.fr.md` |

Le préfixe « Pas à pas » rend chaque nom unique dans OBS : les collections du livre ne se confondent pas avec les vôtres.

## Trois façons d'importer une collection

| Méthode | Python | Ce qui se passe | Quand l'utiliser |
|---|---|---|---|
| A. `installer_ressources.py` | oui | Le script remplace le jeton `@@MEDIAS@@` par le chemin du dossier `medias` de votre ordinateur, dans une copie écrite dans `a-importer/` | Compagnon complet, plusieurs collections |
| B. Dossier d'un projet | non | Les chemins commencent par `./medias/` ; l'importateur d'OBS les rattache au dossier du fichier importé | Un seul projet |
| C. Fichiers manquants | non | OBS signale les médias introuvables ; « Rechercher dans le dossier... » les retrouve par leur nom | Compagnon complet, sans Python |

## Le compagnon complet et les projets autonomes

Chaque archive `obs-studio-pas-a-pas-projet-NN.zip` contient **une copie** des médias, des outils, du corrigé et des profils de son projet : elle fonctionne seule, sans le compagnon complet. Les médias y sont donc présents deux fois au total (dans le compagnon complet et dans l'archive du projet) : c'est voulu, pour qu'un lecteur ne télécharge que ce dont il a besoin. À l'intérieur d'une même archive, aucun fichier n'est en double, sauf exception signalée par `documentation/MANIFESTE.csv`.

## D'où viennent les fichiers

Les collections sont produites à partir de `modeles/*.modele.json` (structure) et de `chaines/*.json` (textes de chaque langue) par `scripts/generer_collections.py` ; les profils, à partir de `modeles/profils.json` par `scripts/generer_profils.py`. Le catalogue `modeles/catalogue.json` relie chaque collection à son chapitre, à son projet et aux réglages à faire après l'import. Vous n'avez pas besoin de ces outils pour suivre le livre.
