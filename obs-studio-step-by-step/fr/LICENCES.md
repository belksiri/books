# Licences

> MIT pour les scripts, CC0 1.0 pour les médias originaux dont l'auteur détient les droits, CC BY 4.0 pour les corrigés. Les textes complets des trois licences sont dans le dossier [`LICENSES/`](LICENSES/).

| Élément | Licence | Texte |
|---|---|---|
| Scripts Python et Lua (`scripts/`, `automatisation/`, `scripts-obs/`), pages HTML de démonstration (`medias/CH03/`, `CH05/`, `CH11/`), configuration du serveur (`serveur/mediamtx-livre.yml`) | MIT | [`LICENSES/MIT.txt`](LICENSES/MIT.txt) |
| Médias de démonstration (`medias/`, sauf les pages HTML) | CC0 1.0 | [`LICENSES/CC0-1.0.txt`](LICENSES/CC0-1.0.txt) |
| Collections, profils, modèles, chaînes, conducteurs (`collections/`, `profils/`, `modeles/`, `chaines/`, `automatisation/*.json`) | CC0 1.0 | [`LICENSES/CC0-1.0.txt`](LICENSES/CC0-1.0.txt) |
| Corrigés (`corriges/`), fiches à imprimer (`fiches/`), guides et documentation (`demarrage/`, `documentation/`, `exercices/`, `projets/`, `mises-a-jour/`, fichiers `LISEZMOI`) | CC BY 4.0 | [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt) |
| Mémento du livre (`fiches/memento.fr.pdf`), extrait du livre | Tous droits réservés ; diffusion gratuite avec le compagnon (décision de l'auteur) | — |

Chaque script porte l'en-tête `SPDX-License-Identifier: MIT`. Copyright © 2026 LHAS BØTI.

**Mention pour réutiliser un corrigé ou une fiche :** « Corrigés de *OBS Studio — Pas à pas*, © 2026 LHAS BØTI, licence CC BY 4.0. »

## Médias

Tous les médias sont des **créations originales** générées par programme pour le livre (`scripts/generer_medias_*.py`, avec FFmpeg et Pillow) : aucune personne réelle, aucune voix réelle, aucune musique, image ou vidéo d'origine tierce. Leur provenance, leur commande de génération et leur empreinte SHA-256 sont dans les manifestes `medias/CHnn/manifeste-medias-CHnn.json` et dans `documentation/MEDIAS.fr.md`.

Polices rendues dans certaines images : DejaVu Sans (licence Bitstream Vera et Arev) ; Aileron, livrée avec Pillow (domaine public, CC0). Les pages HTML et les fenêtres de démonstration (`scripts/application_demonstration.py`, `fenetre_demonstration.py`) n'embarquent aucune police : elles utilisent celles du système du lecteur. La licence d'une police porte sur ses fichiers, non sur le texte affiché dans une image ; ce point reste **à confirmer par l'auteur** avant publication.

## Logiciels et polices non fournis

Ces éléments ne sont **pas** redistribués : le lecteur les obtient lui-même, depuis leur source officielle.

| Élément | Licence | Utilisé pour |
|---|---|---|
| OBS Studio 33.0.3 | GPL-2.0-or-later | Tout le livre |
| Police DejaVu Sans 2.34 (fournie dans `polices/`) | Bitstream Vera et Arev ; modifications DejaVu dans le domaine public | Textes des collections |
| MediaMTX 1.23.0 | MIT | Serveur local du chapitre 12 |
| Bibliothèque Python `websockets` 17.4 | BSD-3-Clause | `automatisation/` (chapitres 14 et 16) |
| FFmpeg | LGPL-2.1-or-later ou GPL selon la compilation | Vérificateurs, génération des médias |
| Pillow | MIT-CMU (HPND) | Génération des images (facultatif) |

La police DejaVu Sans 2.34 est fournie dans `polices/`, inchangée, avec sa notice de licence d'origine (`polices/LICENSE-DejaVu.txt`). Elle n'est pas vendue seule : elle accompagne gratuitement les autres ressources.

## Libellés d'OBS Studio

Les noms de sources et de filtres des collections (`chaines/`) reprennent de courts libellés des fichiers de traduction d'OBS Studio 33.0.3 (GPL-2.0-or-later), pour que les collections correspondent à l'interface. Ce point est **à faire vérifier par l'auteur** avant publication.

## Marques

« OBS » et « OBS Studio » sont des marques de leurs titulaires. Ce compagnon et le livre ne sont ni publiés, ni approuvés, ni relus par l'OBS Project.
