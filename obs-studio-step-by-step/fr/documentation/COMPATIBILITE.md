# Compatibilité des ressources

État au 26/12/2026. Tous les essais réels ont été faits sur **un seul système** : macOS 26 sur un Mac à puce Apple (M1 Pro), avec OBS Studio 33.0.3 et obs-websocket 5.7.6, à partir d'une copie neuve du compagnon (archive décompressée dans un dossier vide).

Légende :

- **Essayé** : essai réel sur le système nommé ;
- **Contrôlé** : contrôle automatique des fichiers ou lecture du code d'OBS 33.0.3, sans manipulation dans OBS ;
- **D'après la documentation** : indication tirée de la documentation officielle et du code source d'OBS.

Les vérifications pratiques ont été réalisées sous macOS avec OBS Studio 33.0.3 ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS. Signalez toute différence (voir `mises-a-jour/`).

## Installation et import

| Ressource | macOS | Windows | Linux |
|---|---|---|---|
| Archive et empreintes (`shasum -a 256 -c SHA256SUMS.txt`) | Essayé : toutes les empreintes conformes | D'après la documentation (`certutil -hashfile`) | D'après la documentation |
| `scripts/installer_ressources.py`, 5 langues | Essayé : 12 collections et 9 profils préparés par langue ; sans `--enregistrements`, aucun dossier n'est écrit | D'après la documentation | D'après la documentation |
| Méthode A — collections préparées par le script, puis **Collection de scènes › Importer...** | Essayé : les 60 collections (12 × 5 langues) chargées par OBS, noms tous différents, scènes, sources, textes et transitions attendus | D'après la documentation | D'après la documentation |
| Méthode B — dossier d'un projet, sans Python | Contrôlé : règle de l'importateur d'OBS 33.0.3 appliquée aux 10 archives de projet, tous les chemins `./medias/…` résolus | D'après la documentation | D'après la documentation |
| Méthode C — **Vérifier les fichiers manquants** › **Rechercher dans le dossier...** | Contrôlé (code d'OBS 33.0.3 : recherche par nom de fichier) | D'après la documentation | D'après la documentation |

## Profils

| Profil | macOS | Windows | Linux |
|---|---|---|---|
| Tutoriel 1080p30, Mouvement 1080p60, Pistes séparées, Émission 4 pistes, Direct local — **x264** | Essayé : enregistrement (ou direct local) réussi pour chacun, aucune image perdue | D'après la documentation : x264 existe sur les trois systèmes | D'après la documentation |
| Tutoriel 1080p30, Mouvement 1080p60, Émission 4 pistes, Direct local — **Apple** | Essayé, même résultat | Sans objet (macOS seulement) | Sans objet |

Mesures faites sur un seul Mac : ce sont des points de départ. Sur un autre ordinateur, commencez par un essai de 30 s (chapitre 8).

## Outils

| Ressource | macOS | Windows | Linux |
|---|---|---|---|
| `verifier_enregistrement.py`, `verifier_pistes.py` | Essayé (cas réussis et cas refusés) | D'après la documentation | D'après la documentation |
| `comparer_images.py` (projet 4) | Essayé | D'après la documentation | D'après la documentation |
| `serveur/mediamtx-livre.yml` (MediaMTX 1.23.0, non fourni) | Essayé : écoute sur la machine seulement (127.0.0.1:1935), clé fictive acceptée, autre clé refusée | D'après la documentation | D'après la documentation |
| `verifier_direct.py`, `horloge.py` | Essayé (directs de 15 à 280 s ; cas refusé : pas de direct) | D'après la documentation | D'après la documentation |
| Caméra virtuelle (projet 6) | Essayé, le client étant OBS lui-même ; aucune application de visioconférence ouverte | D'après la documentation | D'après la documentation (v4l2loopback) |
| `automatisation/` (exemples, `commun.py`, `obsclient.py`) | Essayé avec Python 3.12 et `websockets` ; cas d'erreur essayés (mot de passe absent ou faux, OBS fermé, serveur désactivé, scène inconnue) | D'après la documentation (`.venv\Scripts\activate`, `$env:` sous PowerShell) | D'après la documentation |
| Projet 9 (`prj09_enregistrement.py` et ses tests) | Essayé dans les 5 langues | D'après la documentation | D'après la documentation |
| Projet 10 (`prj10_conducteur.py`, `verifier_emission.py`) | Essayé ; les 12 points d'écoute et de regard de la grille restent à juger par une personne | D'après la documentation | D'après la documentation |
| Scripts intégrés `journal_scenes.lua` et `.py` | Essayé (Lua ; Python 3.11 au format « framework ») | D'après la documentation (Python 64 bits requis) | D'après la documentation |
| `lire_journal.py`, `verifier_collection.py` | Essayé | D'après la documentation (emplacements Windows prévus dans le code) | D'après la documentation |
| `generer_medias_*.py` (facultatifs, Pillow) | Essayé ; la vidéo du chapitre 8 n'est pas reproduite à l'octet près (fond aléatoire), d'où sa fourniture | D'après la documentation | D'après la documentation |

## Sources propres à un système

Les collections contiennent des sources propres à macOS : **Capture d'écran macOS** et la source de périphérique vidéo. Sous Windows ou Linux, OBS les signale comme indisponibles ; remplacez-les par la capture d'écran ou de fenêtre et la source de caméra de votre système (chapitres 3 et 13).

## Police

Les textes des collections utilisent **DejaVu Sans** (Book et Bold). Elle est fournie dans `polices/` (version 2.34) : installez-la avant d'importer une collection (voir `LISEZMOI.md`). Essayé sur macOS : police reconnue par OBS, aucun texte hors de l'image. Sous Linux, elle est souvent déjà installée.
