# Mises à jour d'OBS Studio depuis la version du livre

Le livre décrit **OBS Studio 33.0.3**, publiée le 22 novembre 2026. Cette page dit ce qui change dans les versions suivantes, pour les passages du livre qui dépendent de la version (repère ⚑).

> **État au 26 décembre 2026 :** aucune version plus récente n'a encore été examinée. Rien n'est encore signalé ci-dessous.

## Versions examinées

| Version d'OBS | Date de publication | Examinée le | Effet sur le livre |
|---|---|---|---|
| 33.0.3 | 22/11/2026 | — | Version de référence du livre : toutes les procédures ont été faites avec elle sous macOS |

Une version n'est ajoutée à ce tableau qu'après lecture de ses notes de version officielles et, pour chaque changement signalé, un essai réel ; le niveau de preuve est indiqué à chaque ligne.

## Passages du livre qui dépendent de la version (⚑)

| Chapitre | Passage | Ce qui peut changer |
|---|---|---|
| 2 | Télécharger depuis la source officielle et vérifier le fichier | Adresse des fichiers, empreintes publiées |
| 2 | Windows : installation | Installateur, emplacement des fichiers |
| 2 | macOS : installation et autorisations système | Noms des autorisations dans les Réglages du système |
| 2 | Linux : Flatpak, paquet Ubuntu, X11 et Wayland | Paquets, prise en charge de Wayland |
| 2 | Mettre à jour sans risque ; mode sans échec | Fonctionnement des mises à jour |
| 3 | Retrouver et contrôler le fichier enregistré | Format d'enregistrement par défaut |
| 3 | Adapter l'espace de travail : docks, apparence, taille du texte | Thèmes, docks |
| 4 | Positionner : transformer, aligner, magnétisme, rogner | Menus de transformation |
| 5 | Capture d'écran ; capture de fenêtre et capture d'application | Sources de capture de chaque système |
| 5 | Images, diaporama et couleur unie ; source navigateur | Propriétés des sources |
| 6 | Capturer le son d'une application ou du système ; mélangeur audio ; monitoring | Sources audio, mélangeur |
| 11 | Enregistrer par séquences : pause et marqueurs de chapitre | Marqueurs de chapitre et formats compatibles |
| 12 | Protocoles de diffusion ; débits conseillés par YouTube et Twitch ; configurer un service | Protocoles, services, recommandations des plateformes (consultées le 25/12/2026) |
| 13 | Extension système de la caméra virtuelle sous macOS | Autorisation demandée par macOS |
| 14 | Extensions : gestionnaire, emplacements ; Python et OBS 33.0.3 | Gestionnaire d'extensions, versions de Python acceptées |

## Vérifier vous-même

1. Notez votre version : la barre de titre d'OBS commence par « OBS » suivi du numéro.
2. Lisez les notes de version officielles : <https://github.com/obsproject/obs-studio/releases> et <https://obsproject.com>.
3. Si un écran diffère du livre, cherchez d'abord le même mot dans les menus voisins : un réglage change plus souvent de place que de nom.
4. Les collections et les profils du compagnon ont été faits avec OBS 33.0.3. Une version plus récente les ouvre normalement ; une version plus ancienne peut ignorer certains réglages.

Pour une erreur du livre lui-même, voir [ERRATA.fr.md](ERRATA.fr.md).
